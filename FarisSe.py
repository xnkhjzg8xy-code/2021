import requests

url = "https://www.tiktok.com/passport/web/account/info/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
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
            if "data" in data and data["data"]:
                info = data["data"]
                print("\n✅ Sessionid Hit - شغال")
                print("Name :", info.get("nickname"))
                print("User :", info.get("username"))
                print("Email :", info.get("email"))
                print("Phone Number :", info.get("mobile"))
            else:
                print("\n❌ السيشن منتهي أو غير صحيح")
        else:
            print(f"\n⚠️ خطأ في الاستجابة، جرب من جديد (Status: {res.status_code})")

    except requests.exceptions.RequestException as e:
        print(f"\n⚠️ خطأ في الاتصال بالشبكة: {e}")
    except ValueError:
        print("\n⚠️ الرد القادم من السيرفر ليس بصيغة JSON.")
