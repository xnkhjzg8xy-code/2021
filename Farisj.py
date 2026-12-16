import requests

url = "https://www.tiktok.com/passport/web/account/info/"
headers = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
}

while True:
    sessionid = input("\nأدخل الـ sessionid (أو اكتب exit للخروج): ").strip()

    if sessionid.lower() == "exit":
        break
    if not sessionid:
        print("ما أدخلت شيء، جرب مرة ثانية.")
        continue

    cookies = {"sessionid": sessionid}

    try:
        res = requests.get(url, cookies=cookies, headers=headers, timeout=10)

        if res.status_code == 200:
            data = res.json()
            info = data.get("data") if isinstance(data, dict) else None

            # نتأكد أن info قاموس وفيه اسم أو يوزر فعلي
            if isinstance(info, dict) and (info.get("username") or info.get("nickname")):
                print("\n✅ Sessionid Hit - شغال")
                print("Name :", info.get("nickname"))
                print("User :", info.get("username"))
                print("Email :", info.get("email"))
                print("Phone Number :", info.get("mobile"))
            else:
                print("\n❌ السيشن غير صحيح أو ما رجّع بيانات حساب")
                # إذا تبي تشوف الرد الخام وقت التجربة فك التعليق عن السطر التالي:
                # print("Raw response:", data)
        else:
            print(f"\n⚠️ خطأ في الاستجابة (Status: {res.status_code})")

    except requests.exceptions.RequestException as e:
        print(f"\n⚠️ خطأ في الاتصال بالشبكة: {e}")
    except ValueError:
        print("\n⚠️ الرد القادم من السيرفر ليس بصيغة JSON.")
