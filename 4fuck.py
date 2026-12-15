import os
import time
import json
import socket
import random
import string
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

try:
    from cfonts import render
except ImportError:
    os.system('pip install python-cfonts')
    try:
        from cfonts import render
    except ImportError:
        render = None

socket.has_ipv6 = False


def make_session():
    s = requests.Session()
    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "POST"]
    )
    ad = HTTPAdapter(max_retries=retry,
                     pool_connections=10, pool_maxsize=10)
    s.mount("https://", ad)
    s.mount("http://", ad)
    return s


SESSION = make_session()
SESSION_WH = make_session()

P = "\033[95m"
CY = "\033[96m"
W = "\033[97m"
GR = "\033[92m"
RD = "\033[91m"
YL = "\033[93m"
X = "\033[0m"

URL = "https://www.instagram.com/api/graphql"
DEV_NAME = "By 2019"

DELAY = 0.1


def brand():
    if render:
        try:
            import shutil
            width = shutil.get_terminal_size((80, 20)).columns
        except Exception:
            width = 80
        font = 'chrome' if width >= 75 else 'tiny'
        try:
            print(render('My mood', colors=['magenta', 'cyan'],
                         align='center', font=font))
        except TypeError:
            try:
                print(render('My mood', colors=['magenta', 'cyan'],
                             align='center'))
            except Exception:
                print(f"\n{P}         M Y   M O O D{X}\n")
        except Exception:
            print(f"\n{P}         M Y   M O O D{X}\n")
    else:
        print(f"\n{P}         M Y   M O O D{X}\n")

    print(f"{P}  ╔══════════════════════════════════════════╗{X}")
    print(f"{P}  ║{X}     {W}✦{X}  {CY}{DEV_NAME}{X}  {W}✦{X}                        {P}║{X}")
    print(f"{P}  ╚══════════════════════════════════════════╝{X}\n")


def clean_webhook(w):
    return w.strip().strip('"').strip("'").strip()


def wh_send(webhook_url, content, timeout=15):
    try:
        r = SESSION_WH.post(
            webhook_url,
            json={"content": content},
            timeout=(10, timeout)
        )
        if r.status_code in (200, 204):
            return True, None
        return False, f"HTTP {r.status_code}"
    except requests.exceptions.Timeout:
        return False, "انتهت مهلة الاتصال"
    except requests.exceptions.ConnectionError:
        return False, "تعذر الاتصال بالويب هوك"
    except Exception as e:
        return False, str(e)


def intro():
    os.system('clear')
    brand()

    print(f"{CY}  ╭──────────────────────────────────────────╮{X}")
    print(f"{CY}  │{X}  {W}👋 أهلاً بك في أداة يوزرات إنستغرام{X}      {CY}│{X}")
    print(f"{CY}  │{X}  {YL}   الحقوق : {DEV_2019}{X}                       {CY}│{X}")
    print(f"{CY}  ╰──────────────────────────────────────────╯{X}\n")

    print(f"{CY}  ╭──── 🔗  الويب هوك  ────╮{X}\n")

    while True:
        webhook_url = clean_webhook(input(f"{P}  »  رابط الويب هوك : {X}"))

        if not webhook_url.startswith(("http://", "https://")):
            print(f"{RD}  ✗ رابط الويب هوك غير صحيح{X}\n")
            continue

        print(f"{CY}  ▸ جاري اختبار الويب هوك...{X}")

        login_msg = (
            "✅ تم التشغيل\n"
            "⏳ انتظر الصيد...\n"
            "━━━━━━━━━━━━━━━━━━━━\n"
            f"👨‍💻 {DEV_2019}"
        )

        ok, err = wh_send(webhook_url, login_msg)

        if ok:
            print(f"{GR}  ✓ تم الاتصال بالويب هوك{X}")
            break

        print(f"{RD}  ⚠ {err}{X}")
        print(f"{YL}  ▸ اضغط Enter للمحاولة مرة أخرى...{X}")
        input()
        os.system('clear')
        brand()
        print(f"{CY}  ╭──── 🔗  الويب هوك  ────╮{X}\n")

    os.system('clear')
    brand()
    print(f"{GR}  ✓  تم الدخول، انتظر الصيد...{X}")
    print(f"{YL}  ↳  CTRL + C للإيقاف{X}\n")
    return webhook_url


def gen():
    return ''.join(random.choices(string.ascii_lowercase, k=4))


def check(u):
    payload = {
        'av': "0", 'hl': "ar", '__a': "1", '__req': "17",
        '__ccg': "GOOD", '__rev': "1048436038", '__comet_req': "7",
        'lsd': "AdSt-p-_wWByAdi9hoBpHZL9kKs", 'jazoest': "22366",
        '__spin_r': "1048436038", '__spin_b': "trunk",
        '__spin_t': "1790322985",
        '__crn': "comet.igweb.PolarisCAAIGRegistrationHomepageRoute",
        'fb_api_caller_class': "RelayModern",
        'fb_api_req_friendly_name': "useCAARegistrationFieldValidationQuery",
        'server_timestamps': "true",
        'variables': json.dumps({
            "input": {
                "fetch_username_suggestions": True,
                "field_name": "USERNAME",
                "username": {"sensitive_string_value": u}
            }, "scale": 3
        }),
        'doc_id': "26387190147557007"
    }
    headers = {
        'User-Agent': 'Mozilla/5.0',
        'x-ig-app-id': "936619743392459",
        'x-fb-friendly-name': "useCAARegistrationFieldValidationQuery",
        'x-fb-lsd': "AdSt-p-_wWByAdi9hoBpHZL9kKs",
        'x-asbd-id': "359341",
        'origin': "https://www.instagram.com",
        'referer': "https://www.instagram.com/accounts/emailsignup/",
        'accept-language': "ar,en-US;q=0.7"
    }
    try:
        r = SESSION.post(URL, data=payload, headers=headers,
                         timeout=(3, 8))
        r.raise_for_status()
        d = r.json()
        res = d["data"]["xfb_caa_registration_field_validation"]
        return "GOOD" if res["error"]["message"] is None else "BAD"
    except Exception:
        return "BAD"


def send_hit(webhook_url, u, n):
    msg = (
        f"🎯 صيد رقم {n}\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        f"💎 @{u}\n"
        f"🔗 https://instagram.com/{u}\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        f"👨‍💻 {DEV_2019}"
    )
    return wh_send(webhook_url, msg)


def show_hit(u, n, sent, err=None):
    print(f"\n{GR}  ╔════════════════════════════════════╗{X}")
    print(f"{GR}  ║{X}   💎 {W}صيد رقم {n}{X} : {GR}@{u}{X}")
    if sent:
        print(f"{GR}  ║{X}   📨 {CY}وصل إلى الويب هوك{X}")
    else:
        print(f"{GR}  ║{X}   ⚠️ {RD}{err}{X}")
    print(f"{GR}  ╚════════════════════════════════════╝{X}")


def show_taken(u):
    print(f"{RD}  ✗ @{u} ✦ مستخدم{X}")


def show_bar(checked, good, bad):
    print(f"{P}  ────────────────────────────────{X}")
    print(f"{P}  🔎 {checked}   💎 {good}   🚫 {bad}{X}")
    print(f"{P}  ────────────────────────────────{X}\n")


def main():
    webhook_url = intro()
    if not webhook_url:
        return

    checked = good = bad = 0
    seen = set()

    try:
        while True:
            u = gen()
            if u in seen:
                continue
            seen.add(u)

            res = check(u)
            checked += 1

            if res == "GOOD":
                good += 1
                ok, err = send_hit(webhook_url, u, good)
                show_hit(u, good, ok, err)
                show_bar(checked, good, bad)
            else:
                bad += 1
                show_taken(u)
                if checked % 25 == 0:
                    show_bar(checked, good, bad)

            time.sleep(DELAY)

    except KeyboardInterrupt:
        print(f"\n{YL}  ⏹ إيقاف{X}")
        show_bar(checked, good, bad)
        print(f"{P}  ⟡ {DEV_NAME}{X}")


if __name__ == "__main__":
    main()
