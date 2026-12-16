import requests

sessionid = "YOUR_SESSION_ID"
cookies = {"sessionid": sessionid}
url = "https://www.tiktok.com/passport/web/account/info/"

re = requests.get(url, cookies=cookies)

if re.status_code == 200:
    data = re.json()
    if "data" in data and data["data"]:
        info = data["data"]
        print("Sessionid Hit - شغال")
        print("Name :", info.get("nickname"))
        print("User :", info.get("username"))
        print("Email :", info.get("email"))
        print("Phone Number :", info.get("mobile"))
    else:
        print("السيشن منتهي أو غير صحيح")
else:
    print("خطأ، جرب من جديد. Status:", re.status_code)
