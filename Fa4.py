import os
import sys
import time
import random
import threading
import requests


# ═══════════════════════════════════════════════════════
#                    الألوان الاحترافية
# ═══════════════════════════════════════════════════════
class C:
    R = '\033[0m'
    B = '\033[1m'
    D = '\033[2m'

    RED = '\033[38;5;196m'
    GREEN = '\033[38;5;46m'
    YELLOW = '\033[38;5;226m'
    BLUE = '\033[38;5;39m'
    PURPLE = '\033[38;5;135m'
    CYAN = '\033[38;5;51m'
    PINK = '\033[38;5;213m'
    ORANGE = '\033[38;5;208m'
    WHITE = '\033[38;5;231m'
    GRAY = '\033[38;5;245m'
    GOLD = '\033[38;5;220m'
    LIME = '\033[38;5;154m'
    MAGENTA = '\033[38;5;201m'


DEV_NAME = "By 2019"
GIF_URL = (
    "https://cdn.discordapp.com/attachments/1580512610585944104/"
    "1582384086385950791/BF9763C4-2A73-4A32-A0D5-08D7C4913086.gif"
    "?ex=6b228d85&is=6b213c05&hm=971f3ad7a57179047eec2f2c69a2459ff58295882a23413491fbb84034be4568&"
)


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


# ═══════════════════════════════════════════════════════
#                    شاشة الافتتاح
# ═══════════════════════════════════════════════════════
def splash():
    clear()
    logo = f"""
{C.PURPLE}╔══════════════════════════════════════════════════════════════╗
{C.PURPLE}║{C.R}                                                              {C.PURPLE}║
{C.PURPLE}║{C.R}          {C.PINK}███╗   ███╗ {C.CYAN}███████╗{C.YELLOW}███████╗{C.GREEN}█████╗ {C.BLUE}██╗{C.R}          {C.PURPLE}║
{C.PURPLE}║{C.R}          {C.PINK}████╗ ████║{C.CYAN}╚══███╔╝{C.YELLOW}╚══███╔╝{C.GREEN}██╔══██╗{C.BLUE}██║{C.R}          {C.PURPLE}║
{C.PURPLE}║{C.R}          {C.PINK}██╔████╔██║{C.CYAN}  ███╔╝ {C.YELLOW}  ███╔╝ {C.GREEN}███████║{C.BLUE}██║{C.R}          {C.PURPLE}║
{C.PURPLE}║{C.R}          {C.PINK}██║╚██╔╝██║{C.CYAN} ███╔╝  {C.YELLOW} ███╔╝  {C.GREEN}██╔══██║{C.BLUE}██║{C.R}          {C.PURPLE}║
{C.PURPLE}║{C.R}          {C.PINK}██║ ╚═╝ ██║{C.CYAN}███████╗{C.YELLOW}███████╗{C.GREEN}██║  ██║{C.BLUE}██║{C.R}          {C.PURPLE}║
{C.PURPLE}║{C.R}          {C.PINK}╚═╝     ╚═╝{C.CYAN}╚══════╝{C.YELLOW}╚══════╝{C.GREEN}╚═╝  ╚═╝{C.BLUE}╚═╝{C.R}          {C.PURPLE}║
{C.PURPLE}║{C.R}                                                              {C.PURPLE}║
{C.PURPLE}║{C.R}                    {C.GOLD}⌯ {C.WHITE}{DEV_NAME}{C.GOLD} ⌯{C.R}                           {C.PURPLE}║
{C.PURPLE}║{C.R}              {C.GRAY}TikTok Username Checker{C.R}                         {C.PURPLE}║
{C.PURPLE}║{C.R}                                                              {C.PURPLE}║
{C.PURPLE}╚══════════════════════════════════════════════════════════════╝{C.R}
"""
    print(logo)
    print(f"\n{C.CYAN}                    ⚡ جاري تحميل الأداة...{C.R}\n")
    for i in range(21):
        bar = f"{C.PURPLE}[{C.CYAN}{'█' * i}{C.GRAY}{'░' * (20 - i)}{C.PURPLE}]{C.R}"
        percent = f"{C.GOLD}{i * 5:3d}%{C.R}"
        print(f"\r{C.WHITE}                    {bar} {percent}", end='', flush=True)
        time.sleep(0.05)

    print(f"\n\n{C.GREEN}                    ✓ تم التحميل بنجاح!{C.R}")
    time.sleep(0.5)
    clear()


# ═══════════════════════════════════════════════════════
#                    الواجهة الرئيسية
# ═══════════════════════════════════════════════════════
def banner():
    b = f"""
{C.PURPLE}╔══════════════════════════════════════════════════════════════╗
{C.PURPLE}║{C.R}                                                              {C.PURPLE}║
{C.PURPLE}║{C.R}   {C.CYAN}▀▀█▀▀{C.PINK} ██{C.YELLOW} ██ ██{C.GREEN} █████{C.BLUE} ██  ██{C.MAGENTA} ██{C.R}                        {C.PURPLE}║
{C.PURPLE}║{C.R}   {C.CYAN}  █  {C.PINK} ██{C.YELLOW} ██▄█{C.GREEN}    █ {C.BLUE} ██▄▄██{C.MAGENTA} ██{C.R}                        {C.PURPLE}║
{C.PURPLE}║{C.R}   {C.CYAN}  █  {C.PINK} ██{C.YELLOW}  █ {C.GREEN}    █ {C.BLUE} ██  ██{C.MAGENTA} ██{C.R}                        {C.PURPLE}║
{C.PURPLE}║{C.R}                                                              {C.PURPLE}║
{C.PURPLE}║{C.R}        {C.GOLD}⌯ {C.WHITE}{DEV_NAME}  •  TIKTOK CHECKER{C.GOLD} ⌯{C.R}                    {C.PURPLE}║
{C.PURPLE}║{C.R}              {C.GRAY}Professional Username Checker{C.R}                 {C.PURPLE}║
{C.PURPLE}║{C.R}                                                              {C.PURPLE}║
{C.PURPLE}╚══════════════════════════════════════════════════════════════╝{C.R}

{C.GREEN}  ╭─────────────────────────────────────────────────╮
{C.GREEN}  │  {C.WHITE}👨‍💻 Rights    {C.GREEN}➜  {C.CYAN}{DEV_NAME}{C.GREEN}                       │
{C.GREEN}  ╰─────────────────────────────────────────────────╯{C.R}
"""
    print(b)


def post_webhook(webhook_url, content, gif_url=None):
    payload = {"content": content}
    if gif_url:
        payload["embeds"] = [{"image": {"url": gif_url}}]

    try:
        r = requests.post(webhook_url, json=payload, timeout=10)
        if r.status_code in (200, 204):
            return True, None
        return False, f"HTTP {r.status_code}"
    except Exception as e:
        return False, str(e)


def get_webhook():
    print(f"\n{C.PURPLE}  ╔═══════════════════════════════════════════════╗")
    print(f"{C.PURPLE}  ║{C.R}         {C.GOLD}🔗 إعداد وتست الويب هوك 🔗{C.R}            {C.PURPLE}║")
    print(f"{C.PURPLE}  ╚══════════════════════════════════════════════╝{C.R}\n")

    test_msg = (
        "**اشتغلت الاداه**\n"
        "**اي صيد ينصاد ينرسلك علطول على الويب هوك**\n\n"
        f"{DEV_NAME}"
    )

    while True:
        webhook_url = input(f"  {C.CYAN}└─[{C.WHITE} 🔗 WEBHOOK {C.CYAN}]➜ {C.R}").strip().strip('"').strip("'")
        if not webhook_url.startswith(("http://", "https://")):
            print(f"{C.RED}  ✗ رابط الويب هوك غير صحيح، حاول مرة أخرى{C.R}\n")
            continue

        print(f"{C.CYAN}  ▸ جاري إرسال رسالة التست إلى الويب هوك...{C.R}")
        ok, err = post_webhook(webhook_url, test_msg, GIF_URL)
        if ok:
            print(f"{C.GREEN}  ✓ تم إرسال التست بنجاح!{C.R}")
            print(f"{C.GRAY}  {'━' * 50}{C.R}")
            time.sleep(0.8)
            return webhook_url

        print(f"{C.RED}  ✗ فشل التست: {err}{C.R}\n")


def send_webhook(webhook_url, user):
    msg = (
        f"🎯 تم صيد يوزر TikTok متاح: @{user}\n"
        f"🔗 https://www.tiktok.com/@{user}\n\n"
        f"{DEV_NAME}"
    )
    post_webhook(webhook_url, msg, GIF_URL)


# ═══════════════════════════════════════════════════════
#                   دالة الفحص
# ═══════════════════════════════════════════════════════
def TikTok(user, webhook_url):
    try:
        headers = {
            "Host": "www.tiktok.com",
            "sec-ch-ua": "\" Not A;Brand\";v=\"99\", \"Chromium\";v=\"99\", \"Google Chrome\";v=\"99\"",
            "sec-ch-ua-mobile": "?1",
            "sec-ch-ua-platform": "\"Android\"",
            "upgrade-insecure-requests": "1",
            "user-agent": "Mozilla/5.0 (Linux; Android 8.0.0; Plume L2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.88 Mobile Safari/537.36",
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "sec-fetch-site": "none",
            "sec-fetch-mode": "navigate",
            "sec-fetch-user": "?1",
            "sec-fetch-dest": "document",
            "accept-language": "en-US,en;q=0.9,ar-DZ;q=0.8,ar;q=0.7,fr;q=0.6,hu;q=0.5,zh-CN;q=0.4,zh;q=0.3"
        }

        r = requests.get(f'https://www.tiktok.com/@{user}', headers=headers, timeout=10)
        info = r.text
        get = info.split('webapp.user-detail"')[1].split('"RecommendUserList"')[0]
        uid = get.split('id":"')[1].split('",')[0]
        fol = get.split('followerCount":')[1].split(',"')[0]
        folg = get.split('followingCount":')[1].split(',"')[0]

        print(f"{C.RED}  ✘ {C.WHITE}[{user}]{C.RED} {C.GRAY}مستخدم{C.R} "
              f"{C.CYAN}| F:{fol}{C.PINK} Fg:{folg}{C.R}")

    except (KeyError, IndexError):
        print(f"\n{C.GREEN}  ╔═══════════════════════════════════════════════╗")
        print(f"{C.GREEN}  ║{C.R}       {C.GOLD}🎯 {C.WHITE}صيد يوزر جديد!{C.GOLD} 🎯{C.R}              {C.GREEN}║")
        print(f"{C.GREEN}  ╚═══════════════════════════════════════════════╝{C.R}")
        print(f"{C.LIME}  ╭─────────────────────────────────────────╮")
        print(f"{C.LIME}  │  {C.WHITE}✦ اليوزر {C.LIME}➜  {C.YELLOW}@{user}{C.R}")
        print(f"{C.LIME}  │  {C.WHITE}✦ الحالة {C.LIME}➜  {C.GREEN}✅ متاح{C.R}")
        print(f"{C.LIME}  ╰─────────────────────────────────────────╯{C.R}\n")

        send_webhook(webhook_url, user)

    except requests.exceptions.ConnectionError:
        print(f"\n{C.RED}  ⚠ خطأ في الاتصال! شغّل VPN{C.R}\n")
    except requests.exceptions.Timeout:
        pass
    except Exception:
        pass


# ═══════════════════════════════════════════════════════
#                  توليد اليوزرات
# ═══════════════════════════════════════════════════════
def randomusers(webhook_url):
    while True:
        try:
            ch = '1234567890qwertyuiopasdfghjklzxcvbnm'
            v1 = random.choice(ch); v2 = random.choice(ch)
            v3 = random.choice(ch); v4 = random.choice(ch)
            v5 = random.choice('._'); v6 = '_'

            L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            s = random.choice(L)
            d = random.choice(L.replace(s, ''))
            stru = s * 5 + d
            hh = ''.join(random.sample(stru, 6))

            users = (
                v6 + v1 + v2 + v3,
                v1 + v2 + v3 + v4,
                v2 + v5 + v3 + v4,
                v2 + v3 + v5 + v4,
                v6 + v1 + v2 + v5 + v3,
                v1 + v2 + v3 + v4 + v6,
                v2 + v5 + v3 + v4 + v1,
                v2 + v3 + v5 + v4 + v2,
                hh,
                hh + v6,
            )
            user = random.choice(users)
            TikTok(user, webhook_url)
        except Exception:
            continue


# ═══════════════════════════════════════════════════════
#                    التشغيل الرئيسي
# ═══════════════════════════════════════════════════════
if __name__ == "__main__":
    splash()
    banner()
    webhook_url = get_webhook()

    print(f"\n{C.PURPLE}  ╔═══════════════════════════════════════════════╗")
    print(f"{C.PURPLE}  ║{C.R}      {C.GOLD}⚡ بدء عملية الصيد...{C.R}                   {C.PURPLE}║")
    print(f"{C.PURPLE}  ╚══════════════════════════════════════════════╝{C.R}\n")

    Threads = []
    for _ in range(7):
        t = threading.Thread(target=randomusers, args=(webhook_url,))
        t.daemon = True
        t.start()
        Threads.append(t)

    try:
        for t in Threads:
            t.join()
    except KeyboardInterrupt:
        print(f"\n\n{C.RED}  ✘ تم إيقاف الأداة{C.R}\n")
        sys.exit(0)
