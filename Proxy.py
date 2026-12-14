#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================
  FARIS PROXY HUNTER  v3.0   -   ملف واحد فقط - بدون مكتبات
  hunt  ->  check  ->  target test  ->  clean list
  ----------------------------------------------------------
  By FaRis
================================================================

الاستخدام السريع:

    # فحص عام (سريع) - يطلعلك أكبر عدد بروكسي شغال
    python3 faris.py --limit 3000 --threads 100

    # الفحص على مسار إنستقرام بالذات
    python3 faris.py --target instagram.com/ --limit 3000 --threads 100

    # سكني عراقي فقط
    python3 faris.py --country IQ --target instagram.com/ --limit 5000

الملفات تطلع بمجلد out/ :
    clean.txt        البروكسيات النظيفة (جاهزة للاستخدام)
    clean_target.txt اللي نجحت فعلاً على الهدف (إنستقرام مثلا)
    residential.txt  اللي مو داتاسنتر (سكني/جوال)
    alive.txt        كل اللي اشتغل
    report.csv       تقرير كامل
    proxies.db       قاعدة بيانات (تتراكم بين التشغيلات)

By FaRis
"""

import argparse
import csv
import json
import os
import random
import re
import socket
import sqlite3
import ssl
import struct
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

VERSION = "3.0"
CREDIT = "By FaRis"

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")

# ----------------------------------------------------------------------
#  المصادر (قوائم مجانية تتحدث كل شوية)
# ----------------------------------------------------------------------
SOURCES = [
    # (url, scheme_hint)
    ("https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt", "http"),
    ("https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/http.txt", "http"),
    ("https://raw.githubusercontent.com/monosans/proxy-list/main/proxies/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/http/data.txt", "http"),
    ("https://raw.githubusercontent.com/proxifly/free-proxy-list/main/proxies/protocols/socks5/data.txt", "socks5"),
    ("https://raw.githubusercontent.com/clarketm/proxy-list/master/proxy-list-raw.txt", "http"),
    ("https://raw.githubusercontent.com/mmpx12/proxy-list/master/http.txt", "http"),
    ("https://raw.githubusercontent.com/mmpx12/proxy-list/master/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/http.txt", "http"),
    ("https://raw.githubusercontent.com/ALIILAPRO/Proxy/main/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/vakhov/fresh-proxy-list/master/http.txt", "http"),
    ("https://raw.githubusercontent.com/vakhov/fresh-proxy-list/master/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/zloi-user/hideip.me/main/http.txt", "http"),
    ("https://raw.githubusercontent.com/zloi-user/hideip.me/main/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/roosterkid/openproxylist/main/HTTPS_RAW.txt", "http"),
    ("https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS5_RAW.txt", "socks5"),
    ("https://raw.githubusercontent.com/hookzof/socks5_list/master/proxy.txt", "socks5"),
    ("https://raw.githubusercontent.com/prxchk/proxy-list/main/http.txt", "http"),
    ("https://raw.githubusercontent.com/prxchk/proxy-list/main/socks5.txt", "socks5"),
    ("https://raw.githubusercontent.com/sunny9577/proxy-scraper/master/proxies.txt", "http"),
    ("https://raw.githubusercontent.com/iplocate/free-proxy-list/main/protocols/http.txt", "http"),
    ("https://raw.githubusercontent.com/iplocate/free-proxy-list/main/protocols/socks5.txt", "socks5"),
    ("https://proxyspace.pro/http.txt", "http"),
    ("https://proxyspace.pro/socks5.txt", "socks5"),
    ("https://openproxylist.xyz/http.txt", "http"),
    ("https://openproxylist.xyz/socks5.txt", "socks5"),
    ("https://www.proxy-list.download/api/v1/get?type=http", "http"),
    ("https://www.proxy-list.download/api/v1/get?type=socks5", "socks5"),
    ("https://api.proxyscrape.com/v4/free-proxy-list/get?request=display_proxies&protocol=http&proxy_format=ipport&format=text", "http"),
    ("https://api.proxyscrape.com/v4/free-proxy-list/get?request=display_proxies&protocol=socks5&proxy_format=ipport&format=text", "socks5"),
    ("https://raw.githubusercontent.com/yemixzy/proxy-list/main/proxies/http.txt", "http"),
    ("https://raw.githubusercontent.com/yemixzy/proxy-list/main/proxies/socks5.txt", "socks5"),
]

# علامات الحجب اللي تدل إن البروكسي محروق على الهدف
BLOCK_MARKERS = (
    b"captcha", b"challenge_required", b"checkpoint_required",
    b"please wait a few minutes", b"whoa there", b"rate limit",
    b"access denied", b"too many requests", b"unusual traffic",
    b"blocked", b"forbidden",
)

_print_lock = threading.Lock()


# ----------------------------------------------------------------------
#  بنر
# ----------------------------------------------------------------------
def banner():
    C = "\033[96m"; O = "\033[93m"; D = "\033[90m"; R = "\033[0m"
    art = r"""
  ███████╗ █████╗ ██████╗ ██╗███████╗
  ██╔════╝██╔══██╗██╔══██╗██║██╔════╝
  █████╗  ███████║██████╔╝██║███████╗
  ██╔══╝  ██╔══██║██╔══██╗██║╚════██║
  ██║     ██║  ██║██║  ██║██║███████║
  ╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚══════╝
"""
    print(C + art + R)
    print(C + "      P R O X Y   H U N T E R" + R + O + "   v" + VERSION + R)
    print(D + "      hunt  ·  check  ·  target test  ·  clean" + R)
    print(O + "      ═══════════  " + CREDIT + "  ═══════════" + R + "\n")


def bye(msg=""):
    print("\n\033[93m══════════════════════════════════════\033[0m")
    if msg:
        print(msg)
    print("\033[93m   " + CREDIT + "\033[0m")
    print("\033[93m══════════════════════════════════════\033[0m")


def log(*a):
    with _print_lock:
        print(*a, flush=True)


# ----------------------------------------------------------------------
#  جلب المصادر
# ----------------------------------------------------------------------
def fetch(url, timeout=20):
    try:
        req = Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        with urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return ""


RE_PROTO = re.compile(r"(?:socks5h?|socks4|https?)://(\d{1,3}(?:\.\d{1,3}){3}):(\d{1,5})", re.I)
RE_BARE = re.compile(r"(?<![\d.])(\d{1,3}(?:\.\d{1,3}){3}):(\d{1,5})(?![\d])")


def _valid(ip, port):
    try:
        p = int(port)
    except Exception:
        return False
    if not (0 < p < 65536):
        return False
    return all(0 <= int(x) <= 255 for x in ip.split("."))


def parse_list(text, hint="http"):
    out = []
    if not text:
        return out
    # json?
    t = text.strip()
    if t[:1] in "[{":
        try:
            data = json.loads(t)
            items = data if isinstance(data, list) else data.get("data") or data.get("proxies") or []
            for it in items:
                if isinstance(it, str):
                    out.extend(parse_list(it, hint))
                elif isinstance(it, dict):
                    proto = (it.get("protocol") or it.get("type") or hint).lower()
                    if proto.startswith("socks"):
                        sch = "socks5"
                    else:
                        sch = "http"
                    ip = it.get("ip") or it.get("host") or ""
                    po = it.get("port") or ""
                    if ip and po and _valid(ip, po):
                        out.append((sch, ip, int(po)))
            if out:
                return out
        except Exception:
            pass
    for m in RE_PROTO.finditer(text):
        ip, po = m.group(1), m.group(2)
        if not _valid(ip, po):
            continue
        proto = m.group(0).split("://")[0].lower()
        sch = "socks5" if proto.startswith("socks") else "http"
        out.append((sch, ip, int(po)))
    stripped = RE_PROTO.sub(" ", text)
    for m in RE_BARE.finditer(stripped):
        ip, po = m.group(1), m.group(2)
        if _valid(ip, po):
            out.append((hint, ip, int(po)))
    return out


def hunt(args):
    log("\033[96m[1/3]\033[0m الصيد من المصادر ...")
    seen = set()
    got = []

    def worker(src):
        url, hint = src
        txt = fetch(url, timeout=args.src_timeout)
        return url, hint, parse_list(txt, hint)

    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = [ex.submit(worker, s) for s in SOURCES]
        for i, f in enumerate(as_completed(futs), 1):
            url, hint, lst = f.result()
            new = 0
            for sch, ip, po in lst:
                k = (sch, ip, po)
                if k in seen:
                    continue
                seen.add(k)
                got.append({"scheme": sch, "ip": ip, "port": po,
                            "proxy": "%s://%s:%d" % (sch, ip, po)})
                new += 1
            dom = url.split("/")[2] if "//" in url else url
            log("   \033[90m%-46s %6d جديد\033[0m" % (dom[:46], new))

    log("\033[92m   ✔ مجموعه: %d بروكسي فريد\033[0m" % len(got))
    random.shuffle(got)          # توزيع عشوائي = نتائج مو حصرية على مصدر واحد
    return got


# ----------------------------------------------------------------------
#  طبقة الشبكة (سوكيت خام = بدون مكتبات)
# ----------------------------------------------------------------------
class ProxyDead(Exception):
    pass


def _recv_all(sock, deadline, maxbytes=131072):
    buf = bytearray()
    while len(buf) < maxbytes:
        left = deadline - time.time()
        if left <= 0:
            break
        try:
            sock.settimeout(left)
            chunk = sock.recv(8192)
        except (socket.timeout, ssl.SSLError, OSError):
            break
        if not chunk:
            break
        buf += chunk
        if b"\r\n\r\n" in buf and len(buf) > 512:
            # يكفي - الردود اللي نحتاجها صغيرة
            head, _, body = bytes(buf).partition(b"\r\n\r\n")
            if b"content-length" in head.lower():
                try:
                    cl = int(re.search(rb"content-length:\s*(\d+)", head, re.I).group(1))
                    if len(body) >= min(cl, maxbytes):
                        break
                except Exception:
                    pass
            else:
                break
    return bytes(buf)


def _recvn(sock, n, deadline):
    buf = b""
    while len(buf) < n:
        left = deadline - time.time()
        if left <= 0:
            raise ProxyDead("timeout")
        sock.settimeout(left)
        try:
            chunk = sock.recv(n - len(buf))
        except (socket.timeout, ssl.SSLError, OSError) as e:
            raise ProxyDead("recv %s" % type(e).__name__)
        if not chunk:
            raise ProxyDead("closed")
        buf += chunk
    return buf


def _socks5_handshake(sock, host, port, deadline):
    sock.sendall(b"\x05\x01\x00")
    r = _recvn(sock, 2, deadline)
    if r[1] != 0x00:
        raise ProxyDead("socks5 needs auth")
    hb = host.encode()
    req = b"\x05\x01\x00\x03" + bytes([len(hb)]) + hb + struct.pack(">H", port)
    sock.sendall(req)
    r = _recvn(sock, 4, deadline)
    if r[1] != 0x00:
        raise ProxyDead("socks5 code %d" % r[1])
    atyp = r[3]
    if atyp == 1:
        _recvn(sock, 4, deadline)
    elif atyp == 3:
        ln = _recvn(sock, 1, deadline)[0]
        _recvn(sock, ln, deadline)
    elif atyp == 4:
        _recvn(sock, 16, deadline)
    _recvn(sock, 2, deadline)


def _http_connect(sock, host, port, deadline):
    req = ("CONNECT %s:%d HTTP/1.1\r\nHost: %s:%d\r\nUser-Agent: %s\r\n"
           "Proxy-Connection: Keep-Alive\r\n\r\n" % (host, port, host, port, UA))
    sock.sendall(req.encode())
    buf = b""
    while b"\r\n\r\n" not in buf:
        left = deadline - time.time()
        if left <= 0:
            raise ProxyDead("connect timeout")
        sock.settimeout(left)
        try:
            c = sock.recv(2048)
        except (socket.timeout, OSError):
            raise ProxyDead("connect timeout")
        if not c:
            raise ProxyDead("connect closed")
        buf += c
        if len(buf) > 16384:
            raise ProxyDead("connect garbage")
    line = buf.split(b"\r\n")[0].decode("latin1", "ignore")
    if " 200" not in line:
        raise ProxyDead("connect denied: %s" % line[:60])


def _tls(sock, host, deadline):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        sock.settimeout(max(1.0, deadline - time.time()))
        return ctx.wrap_socket(sock, server_hostname=host)
    except Exception as e:
        raise ProxyDead("tls %s" % type(e).__name__)


def _dechunk(body):
    out = b""
    while True:
        i = body.find(b"\r\n")
        if i < 0:
            break
        try:
            size = int(body[:i].split(b";")[0], 16)
        except Exception:
            break
        if size == 0:
            break
        out += body[i + 2:i + 2 + size]
        body = body[i + 2 + size + 2:]
    return out


def _parse_response(raw):
    if b"\r\n\r\n" not in raw:
        raise ProxyDead("no http response")
    head, _, body = raw.partition(b"\r\n\r\n")
    lines = head.split(b"\r\n")
    m = re.search(rb"HTTP/\d\.\d\s+(\d{3})", lines[0])
    if not m:
        raise ProxyDead("bad status line")
    status = int(m.group(1))
    headers = {}
    for ln in lines[1:]:
        if b":" in ln:
            k, _, v = ln.partition(b":")
            headers[k.strip().lower().decode("latin1", "ignore")] = v.strip().decode("latin1", "ignore")
    if headers.get("transfer-encoding", "").lower() == "chunked":
        body = _dechunk(body)
    return status, headers, body


def request_via(item, url, timeout=9.0, max_body=131072):
    """طلب HTTP/HTTPS عبر البروكسي - سوكيت خام، بدون أي مكتبة."""
    u = urlsplit(url if "://" in url else "http://" + url)
    host = u.hostname
    port = u.port or (443 if u.scheme == "https" else 80)
    path = (u.path or "/") + (("?" + u.query) if u.query else "")
    deadline = time.time() + timeout
    s = None
    wrapped = None
    try:
        s = socket.create_connection((item["ip"], item["port"]), timeout)
        try:
            s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except Exception:
            pass
        if item["scheme"] == "socks5":
            _socks5_handshake(s, host, port, deadline)
            if u.scheme == "https":
                wrapped = _tls(s, host, deadline)
            req = ("GET %s HTTP/1.1\r\nHost: %s\r\nUser-Agent: %s\r\n"
                   "Accept: */*\r\nAccept-Language: en-US,en;q=0.9\r\n"
                   "Connection: close\r\n\r\n" % (path, host, UA))
        else:
            if u.scheme == "http":
                req = ("GET %s HTTP/1.1\r\nHost: %s\r\nUser-Agent: %s\r\n"
                       "Accept: */*\r\nProxy-Connection: close\r\nConnection: close\r\n\r\n"
                       % (url, host, UA))
            else:
                _http_connect(s, host, port, deadline)
                wrapped = _tls(s, host, deadline)
                req = ("GET %s HTTP/1.1\r\nHost: %s\r\nUser-Agent: %s\r\n"
                       "Accept: */*\r\nAccept-Language: en-US,en;q=0.9\r\n"
                       "Connection: close\r\n\r\n" % (path, host, UA))
        sock = wrapped or s
        sock.sendall(req.encode())
        raw = _recv_all(sock, deadline, max_body)
        return _parse_response(raw)
    finally:
        for sk in (wrapped, s):
            if sk is not None:
                try:
                    sk.close()
                except Exception:
                    pass


# ----------------------------------------------------------------------
#  فحص بروكسي واحد
# ----------------------------------------------------------------------
GEO_URL = ("http://ip-api.com/json/?fields=status,message,query,country,"
           "countryCode,regionName,city,as,isp,org,hosting,mobile,proxy")


def check_one(item, args, direct_ip=None):
    res = dict(item)
    res.update({"ok": 0, "exit_ip": "", "cc": "", "country": "", "asn": "", "isp": "",
                "hosting": -1, "mobile": -1, "latency": 0.0,
                "tries": 0, "t_ok": 0, "score": 0, "err": "", "note": ""})
    t0 = time.time()

    # بعض البروكسيات تطلع من مصدر http وهي أصلاً socks5 (أو العكس) -> نجرب الاثنين
    schemes = [item["scheme"], "socks5" if item["scheme"] == "http" else "http"]
    st = hd = body = None
    last_err = ""
    work = dict(item)
    for idx, sch in enumerate(schemes):
        it = dict(item)
        it["scheme"] = sch
        try:
            st, hd, body = request_via(it, GEO_URL, timeout=args.timeout, max_body=8192)
            work = it
            if idx == 1 and st == 200:
                res["scheme"] = sch
                res["proxy"] = "%s://%s:%d" % (sch, item["ip"], item["port"])
            break
        except ProxyDead as e:
            last_err = str(e)[:60]
            # نعيد المحاولة بنوع ثاني فقط إذا وصلنا للبروكسي وتكلمنا معه غلط
            retry = any(k in last_err for k in
                        ("no http response", "bad status line", "closed",
                         "garbage", "socks5", "connect denied"))
            if not retry or idx == 1:
                res["err"] = last_err
                return res
        except Exception as e:
            res["err"] = type(e).__name__
            return res

    res["latency"] = round(time.time() - t0, 2)
    if st != 200:
        res["err"] = "http %d" % st
        return res

    try:
        j = json.loads(body.decode("utf-8", "replace"))
    except Exception:
        if args.no_geo:
            # وضع الفحص السريع: ما نحتاج geo، يكفي إنه رد علينا
            res["ok"] = 1
            res["note"] = "سريع (بلا geo)"
            res["score"] = 45
            return res
        res["err"] = "bad json (بوابة/صفحة بديلة)"
        return res

    if j.get("status") != "success":
        msg = str(j.get("message", ""))
        # البروكسي شغال فعلاً بس المصدر محدود الطلبات
        if "limit" in msg.lower() or "throttl" in msg.lower():
            res["ok"] = 1
            res["note"] = "geo محدود"
            res["score"] = 45
            return res
        res["err"] = msg[:40] or "geo fail"
        return res

    res["ok"] = 1
    res["exit_ip"] = j.get("query", "")
    res["cc"] = (j.get("countryCode") or "").upper()
    res["country"] = j.get("country", "")
    res["asn"] = (j.get("as") or "").split(" ")[0]
    res["isp"] = j.get("isp") or j.get("org") or ""
    res["hosting"] = 1 if j.get("hosting") else 0
    res["mobile"] = 1 if j.get("mobile") else 0

    # بروكسي شفاف = يبيّن IP الحقيقي مالتنا -> نرميه
    if direct_ip and res["exit_ip"] == direct_ip:
        res["ok"] = 0
        res["err"] = "transparent (IP مكشوف)"
        return res

    # ---- السكور ----
    sc = 50
    lat = res["latency"]
    if lat < 0.8:
        sc += 22
    elif lat < 1.6:
        sc += 14
    elif lat < 3.0:
        sc += 6
    elif lat > 6.0:
        sc -= 12

    if res["hosting"] == 1:
        sc -= 28          # داتاسنتر
    else:
        sc += 12          # سكني حقيقي
    if res["mobile"] == 1:
        sc += 6
    if j.get("proxy"):    # معروف كبروكسي بقواعد البيانات
        sc -= 10
    if args.country and res["cc"] != args.country.upper():
        sc -= 45          # دولة غلط = ما ينفع للهدف
        res["note"] = "دولة مختلفة"

    # ---- اختبار الهدف ----
    if args.target and (not args.country or res["cc"] == args.country.upper()):
        res["tries"] = args.tries
        okc = 0
        for _ in range(args.tries):
            try:
                st2, hd2, body2 = request_via(work, args.target, timeout=args.timeout, max_body=32768)
                low = body2.lower()[:20000]
                blocked = any(m in low for m in BLOCK_MARKERS)
                if st2 in (200, 204, 301, 302, 403, 429) and (403 == st2 or 429 == st2):
                    blocked = True
                if st2 in (200, 204, 301, 302) and not blocked:
                    okc += 1
                else:
                    break
            except Exception:
                break
        res["t_ok"] = okc
        res["tries"] = args.tries
        sc += okc * 14
        if okc == 0:
            sc -= 30

    res["score"] = max(0, min(100, sc))
    return res


# ----------------------------------------------------------------------
#  قاعدة البيانات
# ----------------------------------------------------------------------
SCHEMA = """
CREATE TABLE IF NOT EXISTS proxies(
  proxy TEXT PRIMARY KEY, scheme TEXT, ip TEXT, port INTEGER,
  exit_ip TEXT, cc TEXT, country TEXT, asn TEXT, isp TEXT,
  hosting INTEGER, mobile INTEGER, latency REAL,
  tries INTEGER, t_ok INTEGER, score INTEGER, ok INTEGER,
  err TEXT, note TEXT, first_seen REAL, last_check REAL, last_ok REAL
);
CREATE INDEX IF NOT EXISTS i_score ON proxies(score);
CREATE INDEX IF NOT EXISTS i_cc ON proxies(cc);
"""


class DB:
    def __init__(self, path):
        self.lock = threading.Lock()
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        self.c = sqlite3.connect(path, check_same_thread=False)
        self.c.executescript(SCHEMA)
        self.c.commit()

    def recent(self, hours):
        cut = time.time() - hours * 3600
        cur = self.c.execute("SELECT proxy FROM proxies WHERE last_check > ?", (cut,))
        return set(r[0] for r in cur.fetchall())

    def save(self, rows):
        now = time.time()
        with self.lock:
            for r in rows:
                cur = self.c.execute("SELECT first_seen, last_ok FROM proxies WHERE proxy=?", (r["proxy"],))
                ex = cur.fetchone()
                first = ex[0] if ex else now
                last_ok = ex[1] if ex else 0
                if r.get("ok"):
                    last_ok = now
                self.c.execute(
                    "INSERT OR REPLACE INTO proxies VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (r["proxy"], r["scheme"], r["ip"], r["port"], r["exit_ip"], r["cc"],
                     r["country"], r["asn"], r["isp"], r["hosting"], r["mobile"],
                     r["latency"], r["tries"], r["t_ok"], r["score"], r["ok"],
                     r["err"], r["note"], first, now, last_ok))
            self.c.commit()

    def count_ok(self):
        with self.lock:
            return self.c.execute("SELECT COUNT(*) FROM proxies WHERE ok=1").fetchone()[0]


# ----------------------------------------------------------------------
#  الكتابة
# ----------------------------------------------------------------------
def write_outputs(outdir, results, args):
    os.makedirs(outdir, exist_ok=True)
    alive = [r for r in results if r["ok"]]
    alive.sort(key=lambda r: -r["score"])

    def dump(name, rows, fmt):
        with open(os.path.join(outdir, name), "w", encoding="utf-8") as f:
            for r in rows:
                f.write(fmt(r) + "\n")

    plain = lambda r: r["proxy"]
    dump("alive.txt", alive, plain)
    dump("clean_ipport.txt", [r for r in alive if r["score"] >= args.min_score],
         lambda r: "%s:%d" % (r["ip"], r["port"]))
    dump("clean.txt", [r for r in alive if r["score"] >= args.min_score], plain)
    dump("residential.txt",
         [r for r in alive if r["hosting"] == 0 and r["score"] >= args.min_score], plain)
    if args.target:
        dump("clean_target.txt", [r for r in alive if r["t_ok"] > 0], plain)

    with open(os.path.join(outdir, "report.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["proxy", "scheme", "ip", "port", "score", "ok", "cc", "country", "asn",
                    "isp", "hosting", "mobile", "latency", "exit_ip", "tries", "target_ok",
                    "note", "err"])
        for r in sorted(results, key=lambda x: (-x["ok"], -x["score"])):
            w.writerow([r["proxy"], r["scheme"], r["ip"], r["port"], r["score"], r["ok"],
                        r["cc"], r["country"], r["asn"], r["isp"], r["hosting"], r["mobile"],
                        r["latency"], r["exit_ip"], r["tries"], r["t_ok"], r["note"], r["err"]])


# ----------------------------------------------------------------------
#  main
# ----------------------------------------------------------------------
def get_direct_ip():
    for u in ("http://ip-api.com/line/?fields=query", "https://api.ipify.org"):
        try:
            req = Request(u, headers={"User-Agent": UA})
            with urlopen(req, timeout=10) as r:
                ip = r.read().decode().strip().split("\n")[0]
            if re.match(r"^\d+\.\d+\.\d+\.\d+$", ip):
                return ip
        except Exception:
            continue
    return None


def main():
    ap = argparse.ArgumentParser(
        description="FARIS PROXY HUNTER - ملف واحد: صيد + فحص + اختبار هدف + قائمة نظيفة (%s)" % CREDIT)
    ap.add_argument("--target", default="", help="مسار الهدف، مثال: instagram.com/  أو https://www.instagram.com/accounts/login/")
    ap.add_argument("--limit", type=int, default=3000, help="كم بروكسي تفحص (افتراضي 3000)")
    ap.add_argument("--threads", type=int, default=80, help="عدد الثريدات (iSH: 15-25 | VPS: 100-300)")
    ap.add_argument("--timeout", type=float, default=9.0, help="مدة الانتظار للبروكسي الواحد")
    ap.add_argument("--tries", type=int, default=2, help="كم محاولة على الهدف")
    ap.add_argument("--country", default="", help="فلتر دولة، مثال IQ")
    ap.add_argument("--min-score", type=int, default=45, help="أقل سكور للقبول")
    ap.add_argument("--out", default="out", help="مجلد النتائج")
    ap.add_argument("--max-seconds", type=int, default=0, help="وقت أقصى بالثواني (0 = بلا حد)")
    ap.add_argument("--src-timeout", type=float, default=20, help="مهلة تحميل كل مصدر")
    ap.add_argument("--recheck-hours", type=float, default=0, help="تجاهل بروكسي مفحوص قبل X ساعة")
    ap.add_argument("--no-geo", action="store_true", help="فحص اتصال فقط بدون معلومات جغرافية")
    args = ap.parse_args()

    global GEO_URL
    if args.no_geo:
        GEO_URL = "http://ip-api.com/line/?fields=query"

    banner()
    if args.target and "://" not in args.target:
        args.target = "https://" + args.target
    if args.target:
        log("\033[96mالهدف:\033[0m %s" % args.target)
    log("\033[96mثريدات:\033[0m %d   \033[96mحد:\033[0m %d   \033[96mدولة:\033[0m %s\n"
        % (args.threads, args.limit, args.country or "الكل"))

    t_start = time.time()
    db = DB(os.path.join(args.out, "proxies.db"))

    pool = hunt(args)
    if args.recheck_hours > 0:
        skip = db.recent(args.recheck_hours)
        before = len(pool)
        pool = [p for p in pool if p["proxy"] not in skip]
        log("\033[90m   تخطي %d مفحوص سابقاً، باقي %d\033[0m" % (before - len(pool), len(pool)))

    pool = pool[:args.limit]
    total = len(pool)
    if total == 0:
        log("\033[91mما طلع ولا بروكسي من المصادر. جرّب مرة ثانية.\033[0m")
        bye()
        return

    direct_ip = None if args.no_geo else get_direct_ip()
    log("\n\033[96m[2/3]\033[0m فحص %d بروكسي (IP الحقيقي: %s)\n" % (total, direct_ip or "؟"))

    results = []
    done = alive_n = clean_n = target_n = 0
    chunk = max(args.threads * 4, 40)

    with ThreadPoolExecutor(max_workers=args.threads) as ex:
        for i in range(0, total, chunk):
            batch = pool[i:i + chunk]
            futs = [ex.submit(check_one, p, args, direct_ip) for p in batch]
            for f in as_completed(futs):
                r = f.result()
                results.append(r)
                done += 1
                if r["ok"]:
                    alive_n += 1
                    if r["score"] >= args.min_score:
                        clean_n += 1
                    if r["t_ok"] > 0:
                        target_n += 1
                        log("   \033[92m✔ هدف %s  سكور %3d  %5.2fs  %s  %s\033[0m"
                            % (r["cc"] or "??", r["score"], r["latency"], r["proxy"], r["isp"][:28]))
                if done % 50 == 0 or done == total:
                    el = time.time() - t_start
                    log("\033[90m   ... %d/%d  |  شغّال %d  |  نظيف %d  |  هدف %d  |  %.0fs\033[0m"
                        % (done, total, alive_n, clean_n, target_n, el))
            db.save(results[-chunk:])
            write_outputs(args.out, results, args)
            if args.max_seconds and (time.time() - t_start) > args.max_seconds:
                log("\033[93m   وصلنا الوقت الأقصى - نوقف هنا ونحفظ.\033[0m")
                break

    write_outputs(args.out, results, args)
    db.save(results)

    clean = sorted([r for r in results if r["ok"] and r["score"] >= args.min_score],
                   key=lambda r: -r["score"])
    log("\n\033[96m[3/3]\033[0m النتيجة النهائية\n")
    log("   فحصنا          : %d" % done)
    log("   \033[92mشغّال (alive)  : %d\033[0m" % alive_n)
    log("   \033[92mنظيف (clean)   : %d\033[0m  -> out/clean.txt" % len(clean))
    if args.target:
        log("   \033[92mعدّى الهدف     : %d\033[0m  -> out/clean_target.txt" % target_n)
    log("   سكني/جوال      : %d  -> out/residential.txt"
        % len([r for r in clean if r["hosting"] == 0]))
    log("   المجموع بالبنك : %d بروكسي شغّال" % db.count_ok())

    if clean:
        log("\n   \033[93mأقوى 10:\033[0m")
        for r in clean[:10]:
            kind = "جوال" if r["mobile"] == 1 else ("داتا" if r["hosting"] == 1 else "سكني")
            log("   %3d  %-24s %-4s %-6s %5.2fs  %s"
                % (r["score"], r["proxy"], r["cc"] or "--", kind, r["latency"], r["isp"][:24]))

    bye("\033[92mخلصنا. النتائج بمجلد: %s\033[0m" % os.path.abspath(args.out))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        bye("\033[93mوقفت يدوياً.\033[0m")
        sys.exit(1)
