import os
import sys
import asyncio
import aiohttp
import urllib.parse
import re
import random
import binascii
import uuid
import time
import ssl
import uuid
import os
import sys
import requests
from pathlib import Path
import platform
import ctypes
import socket
import time
import signal

import os
import platform
import uuid
import socket
import sys
import time
import ctypes
import requests
from pathlib import Path
import signal

try:
    import MedoSigner
    from MedoSigner import Argus, Gorgon, Ladon, md5
except:
    os.system(f"{sys.executable} -m pip install pycryptodome MedoSigner")
    import MedoSigner
    from MedoSigner import Argus, Gorgon, Ladon, md5

# تعطيل التحقق من شهادات SSL
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

# الألوان
P = '\x1b[1;97m'
B = '\x1b[1;94m'
O = '\x1b[1;96m'
Z = '\x1b[1;30m'
X = '\x1b[1;33m'
F = '\x1b[2;32m'
Z = '\x1b[1;31m'
L = '\x1b[1;95m'
C = '\x1b[2;35m'
A = '\x1b[2;39m'
P = '\x1b[38;5;231m'
J = '\x1b[38;5;208m'
J1 = '\x1b[38;5;202m'
J2 = '\x1b[38;5;203m'
J21 = '\x1b[38;5;204m'
J22 = '\x1b[38;5;209m'
F1 = '\x1b[38;5;76m'
C1 = '\x1b[38;5;120m'
P1 = '\x1b[38;5;150m'
P2 = '\x1b[38;5;190m'
a1 = '\x1b[1;35m'
a2 = '\x1b[1;34m'
a3 = '\x1b[1;32m'
a4 = '\x1b[1;33m'
a5 = '\x1b[1;36m'
RED = '\x1b[1;31m'
ORANGE = '\x1b[38;5;208m'
W = '\x1b[0m'

from cfonts import render


def clear():
    os.system("cls" if os.name == "nt" else "clear")
    rndm = random.choice([a1, a2, a3, a4, a5])
    logo = render('WAYNE',font='block',colors=['cyan'], align='center',letter_spacing=1,line_height=1,background='transparent',max_length=0)
    print(f"{a2}╭───────────────────────────────────────────────────────────╮")
    print(logo)
    print(f"{a2}┣━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┫")
    print(f"{a2} ┃{a4} Tle: {a3}@p_n_m{a2} ┃Ch: {a3}@dev_raven{a2} ┃")
    print(f"{a5}╰───────────────────────────────────────────────────────────╮{W}")


clear()

save_format = ""
print(f"{a2}【 {a3}●{a2} 】{a3}Choose Scraping Mode:")
print(f"{a2}【 {a5}1{a2} 】{a3}Usernames only (without ':')")
print(f"{a2}【 {a5}2{a2} 】{a3}Usernames with passwords (user:pass)")
print(f"{a5}╰──────────────────────────────────────────────────────╯{W}")
mode = input(f"{a2}【 {a5}●{a2} 】{a3}Select Mode (1/2): {W}").strip()
clear()

if mode == "1":
    psw = []
    save_format = "username_only"
elif mode == "2":
    psw_example = 'user,user1,12345678,123456,user123'
    print(f"\n{a2}【 {a3}●{a2} 】{a3}Password example: {a5}{psw_example}{W}")
    psw_input = input(
        f"{a2}【 {a5}●{a2} 】{a3}Enter passwords (comma separated): {W}")
    psw = [p.strip() for p in psw_input.split(',') if p.strip()]
    save_format = "with_passwords"
else:
    exit(f"{RED}Invalid mode selection!{W}")

clear()
a = 0
users = set()
user_queue = asyncio.Queue()
lock = asyncio.Lock()
asian_countries = [("DZ", "Algeria", "الجزائر", "🇩🇿"),("AO", "Angola", "أنغولا", "🇦🇴"),("BJ", "Benin", "بنين", "🇧🇯"),("BW", "Botswana", "بوتسوانا", "🇧🇼"),("BF", "Burkina Faso", "بوركينا فاسو", "🇧🇫"),("BI", "Burundi", "بوروندي", "🇧🇮"),("CV", "Cabo Verde", "الرأس الأخضر", "🇨🇻"),("CM", "Cameroon", "الكاميرون", "🇨🇲"),("CF", "Central African Republic", "جمهورية إفريقيا الوسطى", "🇨🇫"),("TD", "Chad", "تشاد", "🇹🇩"),("KM", "Comoros", "جزر القمر", "🇰🇲"),("CG", "Congo", "الكونغو", "🇨🇬"),("CD", "Democratic Republic of the Congo", "جمهورية الكونغو الديمقراطية", "🇨🇩"),("DJ", "Djibouti", "جيبوتي", "🇩🇯"),("EG", "Egypt", "مصر", "🇪🇬"),("GQ", "Equatorial Guinea", "غينيا الاستوائية", "🇬🇶"),("ER", "Eritrea", "إريتريا", "🇪🇷"),("SZ", "Eswatini", "إسواتيني", "🇸🇿"),("ET", "Ethiopia", "إثيوبيا", "🇪🇹"),("GA", "Gabon", "الغابون", "🇬🇦"),("GM", "Gambia", "غامبيا", "🇬🇲"),("GH", "Ghana", "غانا", "🇬🇭"),("GN", "Guinea", "غينيا", "🇬🇳"),("GW", "Guinea-Bissau", "غينيا بيساو", "🇬🇼"),("CI", "Ivory Coast", "ساحل العاج", "🇨🇮"),("KE", "Kenya", "كينيا", "🇰🇪"),("LS", "Lesotho", "ليسوتو", "🇱🇸"),("LR", "Liberia", "ليبيريا", "🇱🇷"),("LY", "Libya", "ليبيا", "🇱🇾"),("MG", "Madagascar", "مدغشقر", "🇲🇬"),("MW", "Malawi", "مالاوي", "🇲🇼"),("ML", "Mali", "مالي", "🇲🇱"),("MR", "Mauritania", "موريتانيا", "🇲🇷"),("MU", "Mauritius", "موريشيوس", "🇲🇺"),("MA", "Morocco", "المغرب", "🇲🇦"),("MZ", "Mozambique", "موزمبيق", "🇲🇿"),("NA", "Namibia", "ناميبيا", "🇳🇦"),("NE", "Niger", "النيجر", "🇳🇪"),("NG", "Nigeria", "نيجيريا", "🇳🇬"),("RW", "Rwanda", "رواندا", "🇷🇼"),("ST", "Sao Tome and Principe", "ساو تومي وبرينسيبي", "🇸🇹"),("SN", "Senegal", "السنغال", "🇸🇳"),("SC", "Seychelles", "سيشل", "🇸🇨"),("SL", "Sierra Leone", "سيراليون", "🇸🇱"),("SO", "Somalia", "الصومال", "🇸🇴"),("ZA", "South Africa", "جنوب إفريقيا", "🇿🇦"),("SS", "South Sudan", "جنوب السودان", "🇸🇸"),("SD", "Sudan", "السودان", "🇸🇩"),("TZ", "Tanzania", "تنزانيا", "🇹🇿"),("TG", "Togo", "توغو", "🇹🇬"),("TN", "Tunisia", "تونس", "🇹🇳"),("UG", "Uganda", "أوغندا", "🇺🇬"),("ZM", "Zambia", "زامبيا", "🇿🇲"),("ZW", "Zimbabwe", "زيمبابوي", "🇿🇼"),("AF", "Afghanistan", "أفغانستان", "🇦🇫"),("AM", "Armenia", "أرمينيا", "🇦🇲"),("AZ", "Azerbaijan", "أذربيجان", "🇦🇿"),("BH", "Bahrain", "البحرين", "🇧🇭"),("BD", "Bangladesh", "بنغلاديش", "🇧🇩"),("BT", "Bhutan", "بوتان", "🇧🇹"),("BN", "Brunei", "بروناي", "🇧🇳"),("KH", "Cambodia", "كمبوديا", "🇰🇭"),("CN", "China", "الصين", "🇨🇳"),("CY", "Cyprus", "قبرص", "🇨🇾"),("GE", "Georgia", "جورجيا", "🇬🇪"),("IN", "India", "الهند", "🇮🇳"),("ID", "Indonesia", "إندونيسيا", "🇮🇩"),("IR", "Iran", "إيران", "🇮🇷"),("IQ", "Iraq", "العراق", "🇮🇶"),("IL", "Israel", "إسرائيل", "🇮🇱"),("JP", "Japan", "اليابان", "🇯🇵"),("JO", "Jordan", "الأردن", "🇯🇴"),("KZ", "Kazakhstan", "كازاخستان", "🇰🇿"),("KW", "Kuwait", "الكويت", "🇰🇼"),("KG", "Kyrgyzstan", "قرغيزستان", "🇰🇬"),("LA", "Laos", "لاوس", "🇱🇦"),("LB", "Lebanon", "لبنان", "🇱🇧"),("MY", "Malaysia", "ماليزيا", "🇲🇾"),("MV", "Maldives", "المالديف", "🇲🇻"),("MN", "Mongolia", "منغوليا", "🇲🇳"),("MM", "Myanmar", "ميانمار", "🇲🇲"),("NP", "Nepal", "نيبال", "🇳🇵"),("KP", "North Korea", "كوريا الشمالية", "🇰🇵"),("OM", "Oman", "عُمان", "🇴🇲"),("PK", "Pakistan", "باكستان", "🇵🇰"),("PS", "Palestine", "فلسطين", "🇵🇸"),("PH", "Philippines", "الفلبين", "🇵🇭"),("QA", "Qatar", "قطر", "🇶🇦"),("SA", "Saudi Arabia", "السعودية", "🇸🇦"),("SG", "Singapore", "سنغافورة", "🇸🇬"),("KR", "South Korea", "كوريا الجنوبية", "🇰🇷"),("LK", "Sri Lanka", "سريلانكا", "🇱🇰"),("SY", "Syria", "سوريا", "🇸🇾"),("TW", "Taiwan", "تايوان", "🇹🇼"),("TJ", "Tajikistan", "طاجيكستان", "🇹🇯"),("TH", "Thailand", "تايلاند", "🇹🇭"),("TL", "Timor-Leste", "تيمور الشرقية", "🇹🇱"),("TR", "Turkey", "تركيا", "🇹🇷"),("TM", "Turkmenistan", "تركمانستان", "🇹🇲"),("AE", "United Arab Emirates", "الإمارات", "🇦🇪"),("UZ", "Uzbekistan", "أوزبكستان", "🇺🇿"),("VN", "Vietnam", "فيتنام", "🇻🇳"),("YE", "Yemen", "اليمن", "🇾🇪"),("AL", "Albania", "ألبانيا", "🇦🇱"),("AD", "Andorra", "أندورا", "🇦🇩"),("AT", "Austria", "النمسا", "🇦🇹"),("BY", "Belarus", "بيلاروسيا", "🇧🇾"),("BE", "Belgium", "بلجيكا", "🇧🇪"),("BA", "Bosnia and Herzegovina", "البوسنة والهرسك", "🇧🇦"),("BG", "Bulgaria", "بلغاريا", "🇧🇬"),("HR", "Croatia", "كرواتيا", "🇭🇷"),("CZ", "Czech Republic", "التشيك", "🇨🇿"),("DK", "Denmark", "الدنمارك", "🇩🇰"),("EE", "Estonia", "إستونيا", "🇪🇪"),("FI", "Finland", "فنلندا", "🇫🇮"),("FR", "France", "فرنسا", "🇫🇷"),("DE", "Germany", "ألمانيا", "🇩🇪"),("GR", "Greece", "اليونان", "🇬🇷"),("HU", "Hungary", "هنغاريا", "🇭🇺"),("IS", "Iceland", "آيسلندا", "🇮🇸"),("IE", "Ireland", "أيرلندا", "🇮🇪"),("IT", "Italy", "إيطاليا", "🇮🇹"),("LV", "Latvia", "لاتفيا", "🇱🇻"),("LI", "Liechtenstein", "ليختنشتاين", "🇱🇮"),("LT", "Lithuania", "ليتوانيا", "🇱🇹"),("LU", "Luxembourg", "لوكسمبورغ", "🇱🇺"),("MT", "Malta", "مالطا", "🇲🇹"),("MD", "Moldova", "مولدوفا", "🇲🇩"),("MC", "Monaco", "موناكو", "🇲🇨"),("ME", "Montenegro", "الجبل الأسود", "🇲🇪"),("NL", "Netherlands", "هولندا", "🇳🇱"),("MK", "North Macedonia", "مقدونيا الشمالية", "🇲🇰"),("NO", "Norway", "النرويج", "🇳🇴"),("PL", "Poland", "بولندا", "🇵🇱"),("PT", "Portugal", "البرتغال", "🇵🇹"),("RO", "Romania", "رومانيا", "🇷🇴"),("RU", "Russia", "روسيا", "🇷🇺"),("SM", "San Marino", "سان مارينو", "🇸🇲"),("RS", "Serbia", "صربيا", "🇷🇸"),("SK", "Slovakia", "سلوفاكيا", "🇸🇰"),("SI", "Slovenia", "سلوفينيا", "🇸🇮"),("ES", "Spain", "إسبانيا", "🇪🇸"),("SE", "Sweden", "السويد", "🇸🇪"),("CH", "Switzerland", "سويسرا", "🇨🇭"),("UA", "Ukraine", "أوكرانيا", "🇺🇦"),("GB", "United Kingdom", "المملكة المتحدة", "🇬🇧"),("VA", "Vatican City", "الفاتيكان", "🇻🇦"),("AG", "Antigua and Barbuda", "أنتيغوا وبربودا", "🇦🇬"),("AR", "Argentina", "الأرجنتين", "🇦🇷"),("BS", "Bahamas", "جزر البهاما", "🇧🇸"),("BB", "Barbados", "بربادوس", "🇧🇧"),("BZ", "Belize", "بليز", "🇧🇿"),("BO", "Bolivia", "بوليفيا", "🇧🇴"),("BR", "Brazil", "البرازيل", "🇧🇷"),("CA", "Canada", "كندا", "🇨🇦"),("CL", "Chile", "تشيلي", "🇨🇱"),("CO", "Colombia", "كولومبيا", "🇨🇴"),("CR", "Costa Rica", "كوستاريكا", "🇨🇷"),("CU", "Cuba", "كوبا", "🇨🇺"),("DM", "Dominica", "دومينيكا", "🇩🇲"),("DO", "Dominican Republic", "جمهورية الدومينيكان", "🇩🇴"),("EC", "Ecuador", "الإكوادور", "🇪🇨"),("SV", "El Salvador", "السلفادور", "🇸🇻"),("GD", "Grenada", "غرينادا", "🇬🇩"),("GT", "Guatemala", "غواتيمالا", "🇬🇹"),("GY", "Guyana", "غيانا", "🇬🇾"),("HT", "Haiti", "هايتي", "🇭🇹"),("HN", "Honduras", "هندوراس", "🇭🇳"),("JM", "Jamaica", "جامايكا", "🇯🇲"),("MX", "Mexico", "المكسيك", "🇲🇽"),("NI", "Nicaragua", "نيكاراغوا", "🇳🇮"),("PA", "Panama", "بنما", "🇵🇦"),("PY", "Paraguay", "باراغواي", "🇵🇾"),("PE", "Peru", "بيرو", "🇵🇪"),("KN", "Saint Kitts and Nevis", "سانت كيتس ونيفيس", "🇰🇳"),("LC", "Saint Lucia", "سانت لوسيا", "🇱🇨"),("VC", "Saint Vincent and the Grenadines", "سانت فنسنت والغرينادين", "🇻🇨"),("SR", "Suriname", "سورينام", "🇸🇷"),("TT", "Trinidad and Tobago", "ترينيداد وتوباغو", "🇹🇹"),("US", "United States", "الولايات المتحدة", "🇺🇸"),("UY", "Uruguay", "أوروغواي", "🇺🇾"),("VE", "Venezuela", "فنزويلا", "🇻🇪"),("AU", "Australia", "أستراليا", "🇦🇺"),("FJ", "Fiji", "فيجي", "🇫🇯"),("KI", "Kiribati", "كيريباتي", "🇰🇮"),("MH", "Marshall Islands", "جزر مارشال", "🇲🇭"),("FM", "Micronesia", "ميكرونيزيا", "🇫🇲"),("NR", "Nauru", "ناورو", "🇳🇷"),("NZ", "New Zealand", "نيوزيلندا", "🇳🇿"),("PW", "Palau", "بالاو", "🇵🇼"),("PG", "Papua New Guinea", "بابوا غينيا الجديدة", "🇵🇬"),("WS", "Samoa", "ساموا", "🇼🇸"),("SB", "Solomon Islands", "جزر سليمان", "🇸🇧"),("TO", "Tonga", "تونغا", "🇹🇴"),("TV", "Tuvalu", "توفالو", "🇹🇻"),("VU", "Vanuatu", "فانواتو", "🇻🇺")]

for i, (name_en, name_ar, flag, code) in enumerate(asian_countries, start=1):
    print(
        f"{a2}【{a3}{i}{a2}】{a3}{name_en} {a2}| {a5}{name_ar} {flag} {a2}| {a4}[{code}]{W}")

try:
    choice = int(input(f"{a2}【 {a5}●{a2} 】{a3}ENTER{W}: {a5}"))
    if 1 <= choice <= len(asian_countries):
        COUNTRY = asian_countries[choice - 1][0]
    else:
        exit(f"{a2}【 {RED}●{a2} 】{RED}NUMBER NOT FOUND {W}")
except ValueError:
    exit(f"{a2}【 {RED}●{a2} 】{RED}WRONG NUMBER {W}")

clear()
print(f"{a2}【 {a3}●{a2} 】{a3}Example {a2}[{a3}0-10000 | 5000-15000{a2}] {W}")
range_input = input(f"{a2}【 {a5}●{a2} 】{a3}ENTER{W}: {a5}").strip()

try:
    min_followers, max_followers = map(int, range_input.split('-'))
except:
    print(
        f"{a2}【 {a3}●{a2} 】{a3}Example {a2}[{a3}0-10000 | 5000-15000{a2}] {W}")
    exit()

clear()


def Vals():
    return {
        "manifest_version_code": "330802",
        "_rticket": str(round(random.uniform(1.2, 1.6) * 100000000) * -1) + "4632",
        "app_language": "ar",
        "app_type": "normal",
        "iid": str(random.randint(1, 10 ** 19)),
        "channel": "googleplay",
        "device_type": "RMX3511",
        "language": "ar",
        "host_abi": "arm64-v8a",
        "locale": "ar",
        "resolution": "1080*2236",
        "openudid": str(binascii.hexlify(os.urandom(8)).decode()),
        "update_version_code": "330802",
        "ac2": "lte",
        "cdid": str(uuid.uuid4()),
        "sys_region": "IQ",
        "os_api": "33",
        "timezone_name": "Asia/Baghdad",
        "dpi": "360",
        "carrier_region": "IQ",
        "ac": "4g",
        "device_id": str(random.randint(1, 10 ** 19)),
        "os_version": "13",
        "timezone_offset": "10800",
        "version_code": "330802",
        "app_name": "musically_go",
        "ab_version": "33.8.2",
        "version_name": "33.8.2",
        "device_brand": "realme",
        "op_region": "IQ",
        "ssmix": "a",
        "device_platform": "android",
        "build_number": "33.8.2",
        "region": "IQ",
        "aid": "1340",
        "ts": str(round(random.uniform(1.2, 1.6) * 100000000) * -1)
    }, {
        'User-Agent': 'com.zhiliaoapp.musically/2023001020 (Linux; U; Android 13; ar; RMX3511; Build/TP1A.220624.014; Cronet/TTNetVersion:06d6a583 2023-04-17 QuicVersion:d298137e 2023-02-13)'
    }


def sign(params, payload: str = None, sec_device_id: str = "", cookie: str or None = None,
         aid: int = 1233, license_id: int = 1611921764, sdk_version_str: str = "2.3.1.i18n",
         sdk_version: int = 2, platform: int = 19, unix: int = None):
    x_ss_stub = md5(payload.encode('utf-8')
                    ).hexdigest() if payload is not None else None
    if not unix:
        unix = int(time.time())
    return Gorgon(params, unix, payload, cookie).get_value() | {
        "x-ladon": Ladon.encrypt(unix, license_id, aid),
        "x-argus": Argus.get_sign(params, x_ss_stub, unix, platform=platform, aid=aid,
                                  license_id=license_id, sec_device_id=sec_device_id,
                                  sdk_version=sdk_version_str, sdk_version_int=sdk_version)
    }


def pas(username: str):
    if save_format == "username_only":
        return [username]
    ussr = ''.join(re.findall(r'[a-zA-Z]', username))
    hh = []
    for ppsw in psw:
        ppsw = str(ppsw).strip()
        if not ppsw:
            continue
        if ppsw == "user":
            password = username
        elif ppsw.startswith("user") and len(ppsw) > 4:
            suffix = ppsw[4:]
            password = ussr + suffix
        else:
            password = ppsw

        hh.append(f"{username}:{password}")
    return hh


def file(username):
    account = pas(username)
    with open(f"combolist.txt", "a", encoding="utf-8") as f:
        for line in account:
            f.write(line + "\n")


async def get_following(session, user_id):
    global users, a
    token = None
    while True:
        try:
            p, h = Vals()
            signed = sign(params=urllib.parse.urlencode(p),
                          payload="", cookie="")
            h.update({
                'x-ss-req-ticket': signed['x-ss-req-ticket'],
                'x-argus': signed["x-argus"],
                'x-gorgon': signed["x-gorgon"],
                'x-khronos': signed["x-khronos"],
                'x-ladon': signed["x-ladon"]
            })
            base_url = f'https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/following/list/?user_id={user_id}&count=50&source_type=1&request_tag_from=h5&{urllib.parse.urlencode(p)}'
            if token:
                base_url += f"&page_token={urllib.parse.quote(token)}"

            async with session.get(base_url, headers=h, timeout=aiohttp.ClientTimeout(total=30), ssl=ssl_context) as response:
                data = await response.json()

            if "followings" not in data:
                break

            for user in data.get("followings", []):
                reg = user.get("region", "")
                fol = user.get("follower_count", 0)
                username = user.get("unique_id", "")

                async with lock:
                    if username and reg == COUNTRY and min_followers < int(fol) < max_followers and username not in users:
                        a += 1
                        users.add(username)
                        print(
                            f"{a2}【 {a5}{a}{a2} 】{a3}{username} {a2}| {a3}{fol} {a2}| {a3}{reg}{W}")
                        file(username)

            if not data.get("has_more", False):
                break

            token = data.get("next_page_token")
            if not token:
                break

        except Exception as e:
            break


async def info(session, username):
    global users
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Android 10; Pixel 3 Build/QKQ1.200308.002; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/125.0.6394.70 Mobile Safari/537.36 trill_350402 JsSdk/1.0 NetType/MOBILE Channel/googleplay AppName/trill app_version/35.3.1 ByteLocale/en ByteFullLocale/en Region/IN AppId/1180 Spark/1.5.9.1 AppVersion/35.3.1 BytedanceWebview/d8a21c6"
    }
    try:
        async with session.get(f'https://www.tiktok.com/@{username}', headers=headers, timeout=30, ssl=ssl_context) as resp:
            if resp.status != 200:
                return
            tikinfo = await resp.text()

        if 'webapp.user-detail"' not in tikinfo:
            return

        info = str(tikinfo.split('webapp.user-detail"')
                   [1]).split('"RecommendUserList"')[0]
        try:
            user_id = str(info.split('id":"')[1]).split('",')[0]
            following = str(info.split('followingCount":')[1]).split(',"')[0]
            async with lock:
                if username not in users and int(following) >= 100:
                    users.add(username)
                    await user_queue.put(user_id)
        except (IndexError, ValueError):
            pass
    except Exception:
        pass

import random

def V12(COUNTRY):
    language_sets = {
        'ar': ['ضصثقفغعهخحجشسيبلاتنمكطذءؤرىةوزظد', 'abcdefghijklmnopqrstuvwxyz'],
        'cyrillic': ['абвгдеёжзийклмнопрстуфхцчшщъыьэюя', 'abcdefghijklmnopqrstuvwxyz'],
        'th': ['กขฃคฅฆงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ', 'abcdefghijklmnopqrstuvwxyz'],
        'ja': ['あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん', 'abcdefghijklmnopqrstuvwxyz'],
        'ko': ['가나다라마바사아자차카타파하', 'abcdefghijklmnopqrstuvwxyz'],
        'zh': ['的一是不了人我在有他这为之大来以个中上们', 'abcdefghijklmnopqrstuvwxyz'],
        'he': ['אבגדהוזחטיכלמנסעפצקרשתךףץןם', 'abcdefghijklmnopqrstuvwxyz'],
        'fa': ['پچژکگهمنوتآابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی', 'abcdefghijklmnopqrstuvwxyz'],
        'fr': ['abcdefghijklmnopqrstuvwxyzéèêëàâîïôûùç', 'abcdefghijklmnopqrstuvwxyz'],
        'de': ['abcdefghijklmnopqrstuvwxyzäöüß', 'abcdefghijklmnopqrstuvwxyz'],
        'vi': ['abcdefghijklmnopqrstuvwxyzăâđêôơư', 'abcdefghijklmnopqrstuvwxyz'],
        'el': ['αβγδεζηθικλμνξοπρστυφχψω', 'abcdefghijklmnopqrstuvwxyz'],
        'hi': ['कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह', 'abcdefghijklmnopqrstuvwxyz'],
        'ta': ['அஆஇஈஉஊஎஏஐஒஓஔகஙசஜஞடணதநனபமயரலவழளறன', 'abcdefghijklmnopqrstuvwxyz'],
        'si': ['අආඇඈඉඊඋඌඍඎඏඐඑඒඓඔඕඖකඛගඝඞඟචඡජඣඤඥඦටඨඩඪණඬතථදධනඳපඵබභමඹයරලවශෂසහළෆ', 'abcdefghijklmnopqrstuvwxyz'],
        'my': ['ကခဂဃငစဆဇဈဉညတထဒဓနပဖဗဘမယရလဝသဟဠအ', 'abcdefghijklmnopqrstuvwxyz'],
        'bn': ['অআইঈউঊঋএঐওঔকখগঘঙচছজঝঞটঠডঢণতথদধনপফবভমযরলশষসহ', 'abcdefghijklmnopqrstuvwxyz'],
        'km': ['កខគឃងចឆជឈញដឋឌឍណតថទធនបផពភមយរឡលវសហអ', 'abcdefghijklmnopqrstuvwxyz'],
        'default': ['abcdefghijklmnopqrstuvwxyz']
    }

    country_language_map = {
        'ar': ['SA','AE','QA','KW','OM','BH','YE','IQ','SY','JO','LB','PS','EG','SD','LY','TN','DZ','MA','MR','SO','DJ','KM'],
        'cyrillic': ['RU','BY','UA','KZ','KG','TJ','TM','UZ','BG','RS','MK','MN'],
        'zh': ['CN','TW','SG'],
        'ja': ['JP'],
        'ko': ['KR','KP'],
        'hi': ['IN'],
        'ta': ['LK','IN'],
        'si': ['LK'],
        'my': ['MM'],
        'bn': ['BD'],
        'th': ['TH'],
        'km': ['KH'],
        'vi': ['VN'],
        'fa': ['IR','AF'],
        'he': ['IL'],
        'el': ['GR','CY'],
        'fr': ['FR','BE','CH','LU','MC','CA','BJ','BF','CG','CI','CM','GA','GN','ML','NE','SN','TG','CD','CF','DJ','MG','MU','SC','HT','VU'],
        'de': ['DE','AT','CH','LI','LU']
    }

    lang = 'default'
    for key, countries in country_language_map.items():
        if COUNTRY in countries:
            lang = key
            break

    language = language_sets.get(lang, language_sets['default'])
    kew = random.choice(language)
    k = ''.join(random.choice(kew) for _ in range(random.randrange(2, 9)))
    return k


async def search(session):
    while True:
        try:
            username = V12(COUNTRY)
            url = "https://search16-normal-c-alisg.tiktokv.com/aweme/v1/search/user/sug/?iid=" + str(
                random.randint(1, 10 ** 19)) + "&device_id=" + str(random.randint(1, 10 ** 19)) + "&ac=wifi&channel=googleplay&aid=1233&app_name=musical_ly&version_code=300102&version_name=30.1.2&device_platform=android&os=android&ab_version=30.1.2&ssmix=a&device_type=RMX3511&device_brand=realme&language=ar&os_api=33&os_version=13&openudid=" + str(
                binascii.hexlify(os.urandom(8)).decode()) + "&manifest_version_code=2023001020&resolution=1080*2236&dpi=360&update_version_code=2023001020&_rticket=" + str(
                round(random.uniform(1.2, 1.6) * 100000000) * -1) + "4632" + "&current_region=IQ&app_type=normal&sys_region=IQ&mcc_mnc=41805&timezone_name=Asia%2FBaghdad&carrier_region_v2=418&residence=IQ&app_language=ar&carrier_region=IQ&ac2=wifi&uoo=0&op_region=IQ&timezone_offset=10800&build_number=30.1.2&host_abi=arm64-v8a&locale=ar&region=IQ&content_language=gu%2C&ts=" + str(
                round(random.uniform(1.2, 1.6) * 100000000) * -1) + "&cdid=" + str(uuid.uuid4()) + ""

            payload = {'keyword': username, 'count': "100",
                       'source': "tt_ffp_add_friends", 'mention_type': "0"}
            headers = {
                'Host': 'search16-normal-c-alisg.tiktokv.com',
                'User-Agent': "com.zhiliaoapp.musically/2023105030 (Linux; U; Android 13; ar_IQ; RMX3511; Build/TP1A.220624.014; Cronet/TTNetVersion:2fdb62f9 2023-09-06 QuicVersion:bb24d47c 2023-07-19)"
            }

            headers.update(
                sign(url.split('?')[1], payload=urllib.parse.urlencode(payload)))

            async with session.post(url, data=payload, headers=headers, timeout=30, ssl=ssl_context) as response:
                data = await response.json()

            if "sug_list" not in data:
                continue

            ids = [
                item["extra_info"].get("sug_uniq_id")
                for item in data.get("sug_list", [])
                if "extra_info" in item and "sug_uniq_id" in item["extra_info"]
                and re.fullmatch(r"[A-Za-z0-9_]+", item["extra_info"]["sug_uniq_id"])
            ]

            for user in ids:
                await info(session, user)

            await asyncio.sleep(1)

        except Exception:
            pass
        finally:
            await asyncio.sleep(0.5)


async def worker(session):
    while True:
        try:
            user_id = await asyncio.wait_for(user_queue.get(), timeout=60)
            await get_following(session, user_id)
            user_queue.task_done()
        except Exception:
            pass
        finally:
            await asyncio.sleep(0.5)


async def main():
    print(f"{a2}【 {a3}●{a2} 】{a3}Starting scraper...{W}")
    print(f"{a2}【 {a3}●{a2} 】{a3}Country: {COUNTRY}{W}")
    print(f"{a2}【 {a3}●{a2} 】{a3}Followers range: {min_followers}-{max_followers}{W}")
    print(f"{a2}【 {a3}●{a2} 】{a3}Mode: {save_format}{W}")

    try:
        connector = aiohttp.TCPConnector(ssl=ssl_context)
        async with aiohttp.ClientSession(connector=connector) as session:
            workers = [asyncio.create_task(worker(session)) for _ in range(40)]
            searches = [asyncio.create_task(search(session)) for _ in range(5)]

            await asyncio.gather(*workers, *searches, return_exceptions=True)

    except Exception as e:
        print(f"{RED}Error: {e}{W}")
    finally:
        print(f"{a2}【 {a3}●{a2} 】{a3}Scraping completed. Results saved to combolist.txt{W}")

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('')
    except Exception as e:
        print(f"{RED}Error: {e}{W}")
else:exit("stop: @dev_raven")

