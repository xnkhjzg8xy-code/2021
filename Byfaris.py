#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
فحص سيشنات تيك توك (sessionid)
python check_sessions.py sessions.txt
python check_sessions.py sessions.txt -t 10        # لو كثّر rate limit قلل الثردات
الناتج: working.json + working.txt + dead.txt
"""
import argparse, json, re, time, threading, os
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.request import Request, urlopen
from urllib.error import HTTPError

API = ("https://www.tiktok.com/passport/web/account/info/"
       "?aid=1988&app_name=tiktok_web&device_platform=web_pc"
       "&device_id=7250000000000000000&os=linux&region=SA&language=ar")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
HEX32 = re.compile(r"[0-9a-fA-F]{32}")


def load_sessions(path):
    raw = open(path, "r", encoding="utf-8", errors="ignore").read()
    all_ids = [m.lower() for m in HEX32.findall(raw)]
    seen, uniq = set(), []
    for i in all_ids:
        if i not in seen:
            seen.add(i); uniq.append(i)
    return all_ids, uniq


def check(sid, timeout=15, retries=2):
    req = Request(API, headers={
        "User-Agent": UA,
        "Cookie": "sessionid=%s; sessionid_ss=%s" % (sid, sid),
        "Accept": "application/json, text/plain, */*",
        "Accept-Language": "ar-SA,ar;q=0.9,en;q=0.8",
        "Referer": "https://www.tiktok.com/",
    })
    last = ""
    for attempt in range(retries + 1):
        try:
            with urlopen(req, timeout=timeout) as r:
                body = r.read().decode("utf-8", "ignore")
            data = json.loads(body)
            d = data.get("data") or {}
            if d.get("username") or d.get("uid") or d.get("user_id"):
                return {"status": "working", "session": sid, "info": d}
            if d.get("name") == "session_expired":
                return {"status": "dead", "session": sid, "reason": "session_expired"}
            return {"status": "dead", "session": sid,
                    "reason": str(d.get("name") or d.get("description") or data.get("message") or body[:200])}
        except HTTPError as e:
            last = "HTTP %s" % e.code
            if e.code in (403, 429, 500, 502, 503):
                time.sleep(1.5 * (attempt + 1)); continue
            return {"status": "error", "session": sid, "reason": last}
        except Exception as e:
            last = "%s: %s" % (type(e).__name__, e)
            time.sleep(1.0 * (attempt + 1))
    return {"status": "error", "session": sid, "reason": last}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("-t", "--threads", type=int, default=20)
    ap.add_argument("--timeout", type=int, default=15)
    ap.add_argument("-o", "--out", default=".")
    a = ap.parse_args()

    all_ids, ids = load_sessions(a.file)
    print("الأسطر: %d | فريد: %d | مكرر: %d" % (len(all_ids), len(ids), len(all_ids) - len(ids)))

    working, dead, errors = [], [], []
    lock = threading.Lock(); done = 0; t0 = time.time()
    os.makedirs(a.out, exist_ok=True)
    wf = open(os.path.join(a.out, "working.txt"), "a", encoding="utf-8")

    with ThreadPoolExecutor(max_workers=a.threads) as ex:
        futs = [ex.submit(check, s, a.timeout, 2) for s in ids]
        for f in as_completed(futs):
            r = f.result()
            with lock:
                done += 1
                if r["status"] == "working":
                    working.append(r)
                    i = r["info"]
                    u = i.get("username", ""); n = i.get("nickname", "")
                    uid = i.get("uid") or i.get("user_id") or ""
                    line = "%s | @%s | %s | uid=%s" % (r["session"], u, n, uid)
                    print("✅ " + line); wf.write(line + "\n"); wf.flush()
                elif r["status"] == "dead":
                    dead.append(r)
                else:
                    errors.append(r)
                if done % 50 == 0 or done == len(ids):
                    print("... %d/%d | شغال %d | ميت %d | خطأ %d | %.0fs"
                          % (done, len(ids), len(working), len(dead), len(errors), time.time() - t0))
    wf.close()

    json.dump(working, open(os.path.join(a.out, "working.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    with open(os.path.join(a.out, "dead.txt"), "w", encoding="utf-8") as f:
        for r in dead: f.write(r["session"] + "\n")
    print("\n=== النتيجة: شغال %d | ميت %d | خطأ %d | %.0fs ==="
          % (len(working), len(dead), len(errors), time.time() - t0))
    if errors:
        print("أمثلة أخطاء:", json.dumps(errors[:3], ensure_ascii=False))


if __name__ == "__main__":
    main()
