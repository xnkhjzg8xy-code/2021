#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Instagram username / mail checker  -  By FaRis
كل الأخطاء تم إصلاحها: Syntax + Indentation + منطق العمل + السرعة + البروكسي
"""

import base64
import json
import os
import random
import re
import secrets
import subprocess
import sys
import threading
import time
import uuid
import zlib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

# ----------------------------------------------------------------------------
# الإعدادات - عدل من هنا فقط
# ----------------------------------------------------------------------------
MIN_FOLLOWERS = 1
MIN_USERNAME_LEN = 10
SKIP_BIO_KEYWORDS = ["threads"]
SKIP_UNDERSCORE = True

WORKERS = 60              # عدد الثريدات (60 كافي جدا، لا ترفعه فوق 100)
DELAY_MIN = 0.15          # أقل انتظار بين الطلبات (ثانية)
DELAY_MAX = 0.45          # أعلى انتظار بين الطلبات (ثانية)
REQUEST_TIMEOUT = 15      # مهلة الطلب
MAX_RETRY = 2             # عدد مرات إعادة المحاولة
INFO_CACHE_MAX = 5000     # حد الذاكرة للحسابات المحفوظة

PROXY_FILE = "proxies.txt"   # كل سطر بروكسي: host:port  أو  user:pass@host:port
TOKENS_FILE = "tokens.txt"   # Instagram csrf|lsd
GOOGLE_TOKENS_FILE = "gtokens.txt"    # Google TL token
HITS_FILE = "hits-FaRis.txt"

try:
    import requests
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", "requests"])
    import requests

# ----------------------------------------------------------------------------
# حالة عامة
# ----------------------------------------------------------------------------
STOP = threading.Event()
START_TIME = datetime.now()

BLOKS_VERSION = "5e47baf35c5a270b44c8906c8b99063564b30ef69779f3dee0b828bee2e4ef5b"

DOC_IDS = [
    "29609640381972919",
    "28036671149327607",
    "26672929172408668",
]

ID_RANGES = [
    (1500000000, 3000000000),
    (3000000000, 6000000000),
    (6000000000, 11000000000),
    (11000000000, 20000000000),
    (20000000000, 43464475395),
    (43464475395, 50289297647),
    (50289297647, 57464707082),
    (57464707082, 64000000000),
    (64000000000, 75000000000),
]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Linux; Android 14; SM-S921B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.6478.122 Mobile Safari/537.36",
]

FALLBACK_CSRF = "sq5XaD6RSA9C59VYGx7VnAhvCoEx6rPz"
FALLBACK_LSD = "_buLoxfOOT3eDBXjGXlmn9"


def random_ua():
    return random.choice(USER_AGENTS)


# ----------------------------------------------------------------------------
# أدوات مساعدة
# ----------------------------------------------------------------------------
def enable_windows_ansi():
    if os.name != "nt":
        return True
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        kernel32.GetConsoleMode(handle, ctypes.byref(mode))
        kernel32.SetConsoleMode(handle, mode.value | 0x0004)
        return True
    except Exception:
        return False


ANSI_OK = enable_windows_ansi()


def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


def c(code, text):
    if not ANSI_OK:
        return text
    return "\033[%sm%s\033[0m" % (code, text)


def jloads_loose(text):
    """Instagram / Google بترجع ردود فيها بادئة مثل  for (;;);  أو  )]}'  """
    if text is None:
        return None
    text = text.strip()
    for prefix in ("for (;;);", "for(;;);", ")]}'", ")]}\n"):
        if text.startswith(prefix):
            text = text[len(prefix):].lstrip()
            break
    try:
        return json.loads(text)
    except Exception:
        return None


def dig(obj, *path, default=None):
    """قراءة آمنة من dict متداخل بدون ما يكسر البرنامج"""
    cur = obj
    for key in path:
        if isinstance(cur, dict):
            cur = cur.get(key)
        elif isinstance(cur, (list, tuple)) and isinstance(key, int):
            if key >= len(cur):
                return default
            cur = cur[key]
        else:
            return default
        if cur is None:
            return default
    return cur


# ----------------------------------------------------------------------------
# البروكسي (تغيير الاتصالات)
# ----------------------------------------------------------------------------
_proxies = []
_proxy_lock = threading.Lock()


def load_proxies():
    global _proxies
    found = []
    if os.path.exists(PROXY_FILE):
        try:
            with open(PROXY_FILE, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    if "://" not in line:
                        line = "http://" + line
                    found.append(line)
        except Exception:
            pass
    with _proxy_lock:
        _proxies = found
    return found


def pick_proxy():
    with _proxy_lock:
        if not _proxies:
            return None
        return random.choice(_proxies)


# ----------------------------------------------------------------------------
# جلسات لكل ثريد (Session مش آمن بين الثريدات - كان خطأ فادح في النسخة القديمة)
# ----------------------------------------------------------------------------
_tls = threading.local()


def get_session():
    s = getattr(_tls, "session", None)
    if s is None:
        s = requests.Session()
        adapter = requests.adapters.HTTPAdapter(pool_connections=10, pool_maxsize=10, max_retries=0)
        s.mount("https://", adapter)
        s.mount("http://", adapter)
        _tls.session = s
    return s


def http_request(method, url, **kwargs):
    """طلب مع إعادة محاولة + تبديل بروكسي عند الحظر"""
    kwargs.setdefault("timeout", REQUEST_TIMEOUT)
    last_error = None
    for attempt in range(MAX_RETRY + 1):
        proxy = pick_proxy()
        if proxy:
            kwargs["proxies"] = {"http": proxy, "https": proxy}
        else:
            kwargs.pop("proxies", None)
        try:
            resp = get_session().request(method, url, **kwargs)
            if resp.status_code in (429, 403, 503) and attempt < MAX_RETRY:
                time.sleep(1.2 * (attempt + 1) + random.random())
                continue
            return resp
        except Exception as exc:
            last_error = exc
            if attempt < MAX_RETRY:
                time.sleep(0.7 * (attempt + 1) + random.random() * 0.5)
                continue
    if last_error is not None:
        raise last_error
    raise RuntimeError("request failed")


# ----------------------------------------------------------------------------
# الإحصائيات
# ----------------------------------------------------------------------------
class Stats(object):
    def __init__(self):
        self.lock = threading.Lock()
        self.hits = 0
        self.good = 0
        self.taken = 0
        self.bad = 0
        self.limit = 0
        self.skipped = 0
        self.last_mail = "None"

    def bump(self, field, amount=1):
        with self.lock:
            setattr(self, field, getattr(self, field) + amount)

    def mail(self, value):
        with self.lock:
            self.last_mail = value or "None"

    def snapshot(self):
        with self.lock:
            return {
                "hits": self.hits,
                "good": self.good,
                "taken": self.taken,
                "bad": self.bad,
                "limit": self.limit,
                "skipped": self.skipped,
                "mail": self.last_mail,
            }


STATS = Stats()
INFO = {}
info_lock = threading.Lock()

# ----------------------------------------------------------------------------
# التوكنات
# ----------------------------------------------------------------------------
_tok_lock = threading.Lock()
_ig_tokens = {"csrf": "", "lsd": ""}
_google_tl = {"value": ""}


def save_text(path, value):
    try:
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(value)
        os.replace(tmp, path)
    except Exception:
        pass


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().strip()
    except Exception:
        return ""


def load_tokens():
    raw = read_text(TOKENS_FILE)
    if raw and "|" in raw:
        parts = raw.split("|", 1)
        if len(parts) == 2 and parts[0].strip() and parts[1].strip():
            return parts[0].strip(), parts[1].strip()
    with _tok_lock:
        csrf, lsd = _ig_tokens["csrf"], _ig_tokens["lsd"]
    if csrf and lsd:
        return csrf, lsd
    return FALLBACK_CSRF, FALLBACK_LSD


def get_google_tl():
    with _tok_lock:
        if _google_tl["value"]:
            return _google_tl["value"]
    val = read_text(GOOGLE_TOKENS_FILE)
    if not val:
        val = read_text("arastokens.txt")   # توافق مع الملف القديم لو موجود
    return val


# ----------------------------------------------------------------------------
# الشاشة
# ----------------------------------------------------------------------------
_display_lock = threading.Lock()
_display_initialized = False
BOX_LINES = 7


def build_box():
    s = STATS.snapshot()
    elapsed = int((datetime.now() - START_TIME).total_seconds())
    hh, rem = divmod(elapsed, 3600)
    mm, ss = divmod(rem, 60)
    rate = int(s["hits"] / (elapsed / 3600.0)) if elapsed > 3 else 0

    line = "\u2501" * 51
    return [
        c("1;96", line),
        "%s %s   %s %s   %s %s" % (
            c("1;36", "HITS :"), c("1;97", "%-5d" % s["hits"]),
            c("1;32", "GOOD :"), c("1;97", "%-5d" % s["good"]),
            c("1;31", "BAD  :"), c("1;97", "%-5d" % s["bad"]),
        ),
        "%s %s   %s %s   %s %s" % (
            c("1;33", "TAKEN:"), c("1;97", "%-5d" % s["taken"]),
            c("1;35", "LIMIT:"), c("1;97", "%-5d" % s["limit"]),
            c("1;37", "SKIP :"), c("1;97", "%-5d" % s["skipped"]),
        ),
        "%s %s" % (c("1;33", "MAIL :"), c("1;97", s["mail"][:34])),
        "%s %02d:%02d:%02d    HITS/H: %d    WORKERS: %d" % (
            c("1;36", "TIME :"), hh, mm, ss, rate, WORKERS),
        c("1;96", line),
        c("1;95", "        By FaRis"),
    ]


def display():
    global _display_initialized
    with _display_lock:
        box = build_box()
        if not _display_initialized:
            sys.stdout.write("\033[?25l")
            sys.stdout.write("\n" * len(box))
            sys.stdout.flush()
            _display_initialized = True
        sys.stdout.write("\033[%dA" % len(box))
        for line in box:
            sys.stdout.write("\033[2K" + line + "\n")
        sys.stdout.flush()


def display_loop():
    while not STOP.is_set():
        try:
            display()
        except Exception:
            pass
        STOP.wait(1.0)


# ----------------------------------------------------------------------------
# مكتبة النسخة القديمة - مطفية (ما لها داعي، وكل الحقوق مالها انشالت)
# ----------------------------------------------------------------------------
def ensure_helper():
    """المكتبة الخارجية القديمة انشالت - ما يحتاجها الكود."""
    return None


# ----------------------------------------------------------------------------
# تحديث توكن انستقرام (csrf + lsd)
# ----------------------------------------------------------------------------
def refresh_instagram_tokens():
    headers = {
        "User-Agent": random_ua(),
        "x-ig-app-id": "936619743392459",
        "origin": "https://www.instagram.com",
        "referer": "https://www.instagram.com/",
        "accept-language": "en-US,en;q=0.9",
    }
    while not STOP.is_set():
        try:
            resp = http_request("GET", "https://www.instagram.com/", headers=headers)
            resp.encoding = "utf-8"
            csrf = resp.cookies.get("csrftoken", "")
            html = resp.text or ""
            lsd = None
            m = re.search(r'"LSD",\[\],\{"token":"([^"]+)"', html)
            if m:
                lsd = m.group(1)
            else:
                shared = re.search(r"window\._sharedData\s*=\s*(\{.*?\});", html, re.DOTALL)
                if shared:
                    parsed = jloads_loose(shared.group(1))
                    lsd = dig(parsed, "config", "csrf_token")
            if csrf and lsd:
                with _tok_lock:
                    _ig_tokens["csrf"] = csrf
                    _ig_tokens["lsd"] = lsd
                save_text(TOKENS_FILE, "%s|%s" % (csrf, lsd))
        except Exception:
            pass
        STOP.wait(120)


# ----------------------------------------------------------------------------
# تحديث توكن جوجل TL
# ----------------------------------------------------------------------------
GOOGLE_COMMON = {
    "continue": "https://accounts.google.com/ManageAccount?nc=1",
    "azt": "AFoagUUWePV-jOFGpL5c7eI9kfCfGnCl5w:1776669382039",
    "cookiesDisabled": "false",
    "deviceinfo": '[null,null,null,null,null,"IN",null,null,null,"GlifWebSignIn",null,[],null,null,null,null,1,null,0,1,"",null,null,2,2,2]',
    "gmscoreversion": "null",
    "flowName": "GlifWebSignIn",
    "checkConnection": "youtube:301",
    "checkedDomains": "youtube",
    "pstMsg": "1",
}

GOOGLE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "sec-ch-ua": '"Chromium";v="139", "Not;A=Brand";v="99"',
    "x-same-domain": "1",
    "google-accounts-xsrf": "1",
    "sec-ch-ua-mobile": "?1",
    "sec-ch-ua-platform": '"Android"',
    "x-chrome-connected": "source=Chrome,eligible_for_consistency=true",
    "origin": "https://accounts.google.com",
    "x-client-data": "CP/xygE=",
    "sec-fetch-site": "same-origin",
    "sec-fetch-mode": "cors",
    "sec-fetch-dest": "empty",
    "accept-language": "en-IN,en-GB;q=0.9,en-US;q=0.8,en;q=0.7",
    "Cookie": "__Host-GAPS=1:6oR-TWX06t3JKSEu3DqYRT_IWnQLlw:Rc9Z7lHTPNW6qMCN",
}


def refresh_google_token():
    while not STOP.is_set():
        try:
            headers = dict(GOOGLE_HEADERS)
            headers["referer"] = "https://accounts.google.com/createaccount?flowName=GlifWebSignIn&flowEntry=ServiceLogin"

            payload = dict(GOOGLE_COMMON)
            payload["f.req"] = '["AEThLlw3_SjR2r7ZvRrESUg3K4e9eBWmlOC4rULBmw9UAcZVy1db7ezAlKKPXcOeac71VE9Ducrl",null,null,null,null,0,0,"aesowns","aesowns",null,0,null,1,[],1]'

            resp = http_request(
                "POST",
                "https://accounts.google.com/_/signup/validatepersonaldetails",
                params={"hl": "en-GB", "_reqid": "46000", "rt": "j"},
                data=payload,
                headers=headers,
            )
            data = jloads_loose(resp.text)
            tl_1 = dig(data, 0, 1, 2)
            if not tl_1:
                STOP.wait(5)
                continue

            payload = dict(GOOGLE_COMMON)
            payload["f.req"] = '["TL:' + str(tl_1) + '",2015,4,15,2,null,null,0,null,null,0,0]'
            headers["referer"] = (
                "https://accounts.google.com/signup/v2/birthdaygender"
                "?flowName=GlifWebSignIn&flowEntry=ServiceLogin&TL=" + str(tl_1)
            )

            resp = http_request(
                "POST",
                "https://accounts.google.com/_/signup/validatebasicinfo",
                params={"hl": "en-GB", "TL": str(tl_1), "_reqid": "346000", "rt": "j"},
                data=payload,
                headers=headers,
            )
            data = jloads_loose(resp.text)
            raw = dig(data, 0, 0, 4, default="")
            if raw and "TL:" in str(raw):
                tl = str(raw).split("TL:")[1]
                with _tok_lock:
                    _google_tl["value"] = tl
                save_text(GOOGLE_TOKENS_FILE, tl)
        except Exception:
            pass
        STOP.wait(60)


# ----------------------------------------------------------------------------
# استخراج الميل المخفي من انستقرام
# ----------------------------------------------------------------------------
def reset_password(username):
    try:
        headers = {
            "User-Agent": "Instagram 370.1.0.43.96 Android",
            "x-csrftoken": "missing",
            "accept-language": "en-IN, en-US",
            "Content-Type": "application/x-www-form-urlencoded",
            "x-ig-app-id": "936619743392459",
            "x-requested-with": "XMLHttpRequest",
            "origin": "https://www.instagram.com",
            "referer": "https://www.instagram.com/accounts/password/reset/",
        }
        resp = http_request(
            "POST",
            "https://www.instagram.com/api/v1/web/accounts/account_recovery_send_ajax/",
            data={"email_or_username": username, "flow": "fxcal"},
            headers=headers,
        )
        result = jloads_loose(resp.text)
        if isinstance(result, dict) and result.get("status") == "ok":
            return result.get("obfuscated_email") or result.get("contact_point")
        return None
    except Exception:
        return None


def get_masked(query):
    if not query:
        return None
    if SKIP_UNDERSCORE and "_" in query:
        return None
    try:
        s = get_session()
        s.get("https://www.instagram.com/accounts/password/reset/", timeout=REQUEST_TIMEOUT)
        csrf = s.cookies.get("csrftoken", "")
        headers = {
            "User-Agent": random_ua(),
            "X-CSRFToken": csrf,
            "X-IG-App-ID": "936619743392459",
            "X-Requested-With": "XMLHttpRequest",
            "Content-Type": "application/x-www-form-urlencoded",
            "Origin": "https://www.instagram.com",
            "Referer": "https://www.instagram.com/accounts/password/reset/",
        }
        resp = http_request(
            "POST",
            "https://www.instagram.com/api/v1/web/accounts/account_recovery_send_ajax/",
            data={"email_or_username": query},
            headers=headers,
        )
        result = jloads_loose(resp.text)
        if isinstance(result, dict) and result.get("status") == "ok":
            return result.get("obfuscated_email") or result.get("contact_point")
    except Exception:
        pass
    return None


# ----------------------------------------------------------------------------
# بناء params لبلوكس انستقرام (بدل السلسلة العملاقة اللي كانت مكسورة)
# ----------------------------------------------------------------------------
def build_search_params(mail):
    aac = json.dumps({
        "aac_init_timestamp": int(time.time()),
        "aacjid": str(uuid.uuid4()),
        "aaccs": secrets.token_urlsafe(32),
    })
    client = {
        "aac": aac,
        "flash_call_permissions_status": {
            "READ_PHONE_STATE": "PERMANENTLY_DENIED",
            "READ_CALL_LOG": "DENIED",
            "ANSWER_PHONE_CALLS": "DENIED",
        },
        "was_headers_prefill_available": 0,
        "network_bssid": None,
        "sfdid": "",
        "fetched_email_token_list": {},
        "search_query": mail,
        "auth_secure_device_id": "",
        "ig_oauth_token": [],
        "cloud_trust_token": None,
        "was_headers_prefill_used": 0,
        "sso_accounts_auth_data": [],
        "encrypted_msisdn": "",
        "device_network_info": None,
        "text_input_id": "akyuf0:61",
        "zero_balance_state": None,
        "android_build_type": "release",
        "accounts_list": [],
        "is_oauth_without_permission": 0,
        "ig_android_qe_device_id": DEVICE_ID,
        "gms_incoming_call_retriever_eligibility": "client_not_supported",
        "search_screen_type": "email_or_username",
        "is_whatsapp_installed": 1,
        "lois_settings": {"lois_token": ""},
        "ig_vetted_device_nonce": None,
        "headers_infra_flow_id": "",
        "fetched_email_list": [],
    }
    server = {
        "event_request_id": str(uuid.uuid4()),
        "is_from_logged_out": 0,
        "layered_homepage_experiment_group": None,
        "device_id": DEVICE_ID,
        "login_surface": "login_home",
        "waterfall_id": str(uuid.uuid4()),
        "INTERNAL__latency_qpl_instance_id": 63987980400102,
        "is_platform_login": 0,
        "context_data": "",
        "login_entry_point": "logged_out",
        "INTERNAL__latency_qpl_marker_id": 36707139,
        "family_device_id": FAMILY_ID,
        "offline_experiment_group": "caa_iteration_v3_perf_ig_4",
        "access_flow_version": "pre_mt_behavior",
        "is_from_logged_in_switcher": 0,
        "qe_device_id": DEVICE_ID,
    }
    return json.dumps({"client_input_params": client, "server_params": server})


DEVICE_ID = str(uuid.uuid4())
FAMILY_ID = str(uuid.uuid4())
ANDROID_ID = "android-" + secrets.token_hex(8)


def lookup(mail):
    if STOP.is_set() or not mail:
        return
    if SKIP_UNDERSCORE and "_" in mail:
        return

    url = "https://i.instagram.com/api/v1/bloks/async_action/com.bloks.www.caa.ar.search.async/"
    payload = {
        "params": build_search_params(mail),
        "bk_client_context": json.dumps(
            {"bloks_version": BLOKS_VERSION, "styles_id": "instagram"}),
        "bloks_versioning_id": BLOKS_VERSION,
    }
    headers = {
        "User-Agent": "Instagram 370.1.0.43.96 Android (34/14; 450dpi; 1080x2207; samsung; SM-A235F; a23; qcom; en_IN; 704872281)",
        "accept-language": "en-IN, en-US",
        "x-bloks-version-id": BLOKS_VERSION,
        "x-fb-friendly-name": "IgApi: bloks/async_action/com.bloks.www.caa.ar.search.async/",
        "x-ig-android-id": ANDROID_ID,
        "x-ig-app-id": "567067343352427",
        "x-ig-app-locale": "en_IN",
        "x-ig-client-endpoint": "com.bloks.www.caa.ar.search",
        "x-ig-device-id": DEVICE_ID,
        "x-ig-family-device-id": FAMILY_ID,
        "x-ig-timezone-offset": str(int(datetime.now().astimezone().utcoffset().total_seconds())),
        "x-mid": base64.urlsafe_b64encode(secrets.token_bytes(18)).decode().rstrip("="),
        "x-pigeon-rawclienttime": str(time.time()),
        "x-pigeon-session-id": "UFS-%s-0" % uuid.uuid4(),
    }
    try:
        resp = http_request("POST", url, data=payload, headers=headers)
        text = resp.text or ""
        if mail in text:
            STATS.bump("good")
            check_gmail(mail)
        elif "Sorry, something" in text or resp.status_code == 429:
            STATS.bump("limit")
        else:
            STATS.bump("bad")
    except Exception:
        STATS.bump("bad")


# ----------------------------------------------------------------------------
# فحص جوجل
# ----------------------------------------------------------------------------
def check_gmail(mail):
    if STOP.is_set():
        return
    usr = mail.split("@")[0]

    if SKIP_UNDERSCORE and ("_" in usr or "_" in mail):
        return

    masked = reset_password(usr)
    if masked:
        STATS.bump("hits")
        send_hit_notification(masked, usr, mail)
        return

    tl = get_google_tl()
    if not tl:
        return

    headers = dict(GOOGLE_HEADERS)
    headers["referer"] = (
        "https://accounts.google.com/signup/v2/createusername"
        "?flowName=GlifWebSignIn&flowEntry=ServiceLogin&TL=" + tl)

    payload = dict(GOOGLE_COMMON)
    payload["f.req"] = '["TL:' + tl + '","' + usr + '",0,0,1,null,1,2464]'

    try:
        resp = http_request(
            "POST",
            "https://accounts.google.com/_/signup/usernameavailability",
            params={"hl": "en-GB", "TL": tl, "_reqid": "446000", "rt": "j"},
            data=payload,
            headers=headers,
        )
        text = resp.text or ""
        if '"gf.uar",1' in text:
            STATS.bump("hits")
            gmail = get_masked(usr)
            send_hit_notification(gmail, usr, mail)
        else:
            STATS.bump("taken")
    except Exception:
        STATS.bump("bad")


# ----------------------------------------------------------------------------
# إرسال النتيجة
# ----------------------------------------------------------------------------
BOT_TOKEN = ""
CHAT_ID = ""


def send_hit_notification(gmail, usr, mail):
    with info_lock:
        data = dict(INFO.get(usr, {}))

    followers = data.get("follower_count", "N/A")
    following = data.get("following_count", "N/A")
    posts = data.get("media_count", 0) or 0
    full_name = data.get("full_name", "N/A")
    is_private = data.get("is_private", "N/A")
    is_business = data.get("is_business", "N/A")
    meta_status = "Meta" if posts > 20 else "Fresh"
    restore_email = gmail if gmail else "Not Found"

    msg = (
        "INSTAGRAM HITS\n"
        "----------------------------\n"
        "NAME       :  %s\n"
        "USERNAME   :  @%s\n"
        "EMAIL      :  %s\n"
        "RECOVERY   :  %s\n"
        "FOLLOWERS  :  %s\n"
        "FOLLOWING  :  %s\n"
        "POST       :  %s\n"
        "PRIVATE    :  %s\n"
        "BUSINESS   :  %s\n"
        "MONI       :  %s\n"
        "LINK       :  instagram.com/%s\n"
        "----------------------------\n"
        "By FaRis\n"
    ) % (full_name, usr, mail, restore_email, followers, following,
         posts, is_private, is_business, meta_status, usr)

    # دائما احفظ النتيجة على القرص - ما تعتمد على تيليجرام فقط
    try:
        with open(HITS_FILE, "a", encoding="utf-8") as f:
            f.write(msg + "\n")
    except Exception:
        pass

    if BOT_TOKEN and CHAT_ID:
        try:
            http_request(
                "POST",
                "https://api.telegram.org/bot%s/sendMessage" % BOT_TOKEN,
                json={"chat_id": CHAT_ID, "text": msg},
            )
        except Exception:
            pass


def store_info(username, user):
    with info_lock:
        if len(INFO) >= INFO_CACHE_MAX:
            try:
                INFO.pop(next(iter(INFO)))
            except Exception:
                pass
        INFO[username] = user


# ----------------------------------------------------------------------------
# سحب الأسماء
# ----------------------------------------------------------------------------
def fetch_user():
    csrf, lsd = load_tokens()

    headers = {
        "User-Agent": random_ua(),
        "Content-Type": "application/x-www-form-urlencoded",
        "x-bloks-version-id": "f0fd53409d7667526e529854656fe20159af8b76db89f40c333e593b51a2ce10",
        "x-ig-app-id": "936619743392459",
        "x-fb-lsd": lsd,
        "x-csrftoken": csrf,
        "origin": "https://www.instagram.com",
        "referer": "https://www.instagram.com/",
        "sec-fetch-site": "same-origin",
        "accept-language": "en-US,en;q=0.9",
    }

    lo, hi = random.choice(ID_RANGES)
    user_id = random.randint(lo, hi)

    variables = {
        "enable_integrity_filters": True,
        "id": str(user_id),
        "__relay_internal__pv__PolarisCannesGuardianExperienceEnabledrelayprovider": True,
        "__relay_internal__pv__PolarisCASB976ProfileEnabledrelayprovider": False,
        "__relay_internal__pv__PolarisProfileInformTreatmentBannerEnabledrelayprovider": False,
        "__relay_internal__pv__PolarisWebSchoolsEnabledrelayprovider": False,
        "__relay_internal__pv__PolarisProfileRingsGradientEnabledrelayprovider": True,
        "__relay_internal__pv__PolarisDSA16EntrypointEnabledrelayprovider": False,
        "__relay_internal__pv__PolarisRepostsConsumptionEnabledrelayprovider": True,
        "__relay_internal__pv__PolarisShortDramaEnabledrelayprovider": True,
    }

    payload = {
        "lsd": lsd,
        "fb_api_caller_class": "RelayModern",
        "fb_api_req_friendly_name": "PolarisProfilePageContentQuery",
        "variables": json.dumps(variables, separators=(",", ":")),
        "server_timestamps": "true",
        "doc_id": random.choice(DOC_IDS),
    }

    resp = http_request(
        "POST",
        "https://www.instagram.com/api/graphql",
        headers=headers,
        data=payload,
    )

    data = jloads_loose(resp.text)
    if not isinstance(data, dict):
        return

    user = re_safe_dict(data.get("data")).get("user")
    if not isinstance(user, dict):
        return

    username = user.get("username")
    followers = user.get("follower_count", 0) or 0
    pk_id = user.get("pk")
    biography = (user.get("biography") or "")

    if not (username and pk_id and followers and followers >= MIN_FOLLOWERS):
        STATS.bump("skipped")
        return
    if SKIP_UNDERSCORE and "_" in username:
        STATS.bump("skipped")
        return
    if len(username) < MIN_USERNAME_LEN:
        STATS.bump("skipped")
        return
    if any(kw in biography.lower() for kw in SKIP_BIO_KEYWORDS):
        STATS.bump("skipped")
        return

    store_info(username, user)
    mail = username + "@gmail.com"
    STATS.mail(mail)
    lookup(mail)


def re_safe_dict(value):
    return value if isinstance(value, dict) else {}


def username_worker():
    while not STOP.is_set():
        try:
            fetch_user()
        except Exception:
            STATS.bump("bad")
        STOP.wait(random.uniform(DELAY_MIN, DELAY_MAX))


# ----------------------------------------------------------------------------
# التشغيل
# ----------------------------------------------------------------------------
# ----------------------------------------------------------------------------
# البانر (نفس صورة البانر اللي جت منك - مرسوم بألوان الطرفية)
# ----------------------------------------------------------------------------
BANNER_B64 = (
    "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"
)

_banner_cache = {"txt": None}


def banner_art():
    if _banner_cache["txt"] is None:
        try:
            _banner_cache["txt"] = zlib.decompress(base64.b64decode(BANNER_B64)).decode("utf-8")
        except Exception:
            _banner_cache["txt"] = ""
    return _banner_cache["txt"]


def banner():
    clear_screen()
    art = banner_art()
    if art:
        print(art)
    print(c("1;95", " " * 9 + "By FaRis"))
    print(c("1;96", "\u2501" * 51))
    print(c("1;33", "        threads: %d   proxy pool: %s" % (WORKERS, "ON" if _proxies else "OFF")))
    print(c("1;96", "\u2501" * 51))
    print("")


def main():
    global BOT_TOKEN, CHAT_ID, WORKERS

    load_proxies()


    ensure_helper()

    banner()
    CHAT_ID = input(" CHAT ID  : ").strip()
    BOT_TOKEN = input(" BOT TOKEN : ").strip()

    try:
        workers_in = input(" WORKERS (Enter = %d) : " % WORKERS).strip()
        if workers_in.isdigit() and 1 <= int(workers_in) <= 200:
            WORKERS = int(workers_in)
    except EOFError:
        pass

    clear_screen()

    threading.Thread(target=refresh_instagram_tokens, daemon=True).start()
    threading.Thread(target=refresh_google_token, daemon=True).start()
    threading.Thread(target=display_loop, daemon=True).start()

    # انتظر أول توكن قبل ما نبدأ الضرب
    for _ in range(20):
        if load_tokens()[0] != FALLBACK_CSRF:
            break
        STOP.wait(0.5)

    print(c("1;32", " [*] started with %d workers" % WORKERS))
    print(c("1;33", " [*] Ctrl+C للخروج\n"))
    time.sleep(1)

    executor = ThreadPoolExecutor(max_workers=WORKERS)
    try:
        for _ in range(WORKERS):
            executor.submit(username_worker)
        while not STOP.is_set():
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\n" + c("1;33", " [!] stopping..."))
        STOP.set()
    finally:
        STOP.set()
        executor.shutdown(wait=False)

        s = STATS.snapshot()
        print(c("1;96", "\u2501" * 51))
        print(c("1;97", " HITS: %d   GOOD: %d   TAKEN: %d   BAD: %d   LIMIT: %d   SKIP: %d" % (
            s["hits"], s["good"], s["taken"], s["bad"], s["limit"], s["skipped"])))
        print(c("1;97", " النتائج محفوظة في: %s" % HITS_FILE))
        print(c("1;96", "\u2501" * 51))
        try:
            sys.stdout.write("\033[?25h")
        except Exception:
            pass


if __name__ == "__main__":
    main()
