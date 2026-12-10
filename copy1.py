import requests,random,os,threading
from user_agent import generate_user_agent
import requests


def ins(mk):
				url = 'https://www.instagram.com/api/v1/web/accounts/check_email/'
				headers = {
                'Host': 'www.instagram.com',
                'Content-Length': '22',
                'Sec-Ch-UA': '"Android WebView";v="119", "Chromium";v="119", "Not?A_Brand";v="24"',
                'X-Ig-Www-Claim': '0',
                'Sec-Ch-UA-Platform-Version': '"11.0.0"',
                'X-Requested-With': 'XMLHttpRequest',
                'Dpr': '2',
                'Sec-Ch-UA-Full-Version-List': '"Android WebView";v="119.0.6045.163", "Chromium";v="119.0.6045.163", "Not?A_Brand";v="24.0.0.0"',
                'X-Csrftoken': 'VePQfPfUYHlwXGsHe74dBAYcUJ4dwNR6',
                'Sec-Ch-UA-Model': '"RMX3231"',
                'Sec-Ch-UA-Platform': '"Android"',
                'X-Ig-App-Id': '1217981644879628',
                'Sec-Ch-Prefers-Color-Scheme': 'light',
                'Sec-Ch-UA-Mobile': '?1',
                'X-Instagram-Ajax': '1010142781',
                'User-Agent': generate_user_agent(),
                'Viewport-Width': '360',
                'Content-Type': 'application/x-www-form-urlencoded',
                'Accept': '*/*',
                'X-Asbd-Id': '129477',
                'Origin': 'https://www.instagram.com',
                'Sec-Fetch-Site': 'same-origin',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Dest': 'empty',
                'Referer': 'https://www.instagram.com/accounts/signup/email/',
                'Accept-Encoding': 'gzip, deflate, br',
                'Accept-Language': 'ar-IQ,ar;q=0.9,en-US;q=0.8,en;q=0.7',
                }
 
				cookies = {
                'csrftoken': 'VePQfPfUYHlwXGsHe74dBAYcUJ4dwNR6',
                'mid': 'ZWlr6AABAAHM2vzmuOS-uwLYhgXX',
                'ig_nrcb': '1',
                'datr': '5GtpZXKDqnzbfcIZg0FLkRqv',
                'ig_did': 'B2B00EA7-37E3-45D1-B806-DA1FFFB7D82D',
                }
                

				data = {'email': mk}
				res = requests.post(url, headers=headers, cookies=cookies, data=data).text
				if "email_is_taken" in res:
					return True
				else:
					return False


#''
def hi(email):
	url = "https://hi2.in/api/custom"
	payload = "domain=%40hi2.in&prefix="+email+"&recaptcha=03AFcWeA78Fuyw1lUt3vk4wGYZdr9Q2TzlejYbgoC27uQIFIc2Yp0RmAFzhz_WEuJSfPBrMOSg6yZzNaW5-096PDxuoo4M-90OUEez8nlC7G9ykprtjGs2QhBef5krpohcnXC87aUZRojQnzfjUMFUA0sRYkFUZ5BNVgHZWSi6C9NFFhm_czheYRtmtTYGPh8rw6vIZnMuSGa723pD5HMoNV0fQbNbGehXrDN9hL6ZeNMHG-gs_QUZO8XrOV4iNtmn4-fw2hmD_uIJGwRI33fA_W6kIbZK3tTBx4msgPnafVbI3ruS-ZD-r4DzArvQq06IPeOZjevSKgwzw9aWesh3k2h0JijP-UU7zyBwGcjT85DxkapBbcabHUYeclmQxbeYvLOjJG8huqLSm2WY327vhvmZTas6P2TaXNoDJ4rs5MY6OEUGJ5ZEf11l46P4Ob9Kyf-_iUBpEgHzCk33bvNb-aghS9uGGH0vozvv0kAZdEH0FSWaChiJhkKliXbDDiCIh0eTe84te8r-4pLwdX3tgxaS3NyidlVz8btHU1g4xrSBmqU4dWYwrkcRwbNV-Ig9E8ACUA7LZmTFDEKIm3ZrQ1xF_ev4jjHL--TOvIU32TInf2rhuenPc1mHvjDM87ckngozj-HiH5j2IlmW8uoZ4FfoKkOOijGEC9HR2Yw27cBpmP9k3g8uqtl4E4maU8djnCeCSGJTkc4BwAsl05nibmxOrl0hfQ8bSXk8nAmVQ_UPYoxLf0oE8Moz0zQY-MaTeSI6hYkScx1f1jhqO2ji9ZlhytVLhndth66tmGu7fnW6ckhB5eYCL0xBAJSF4oZLox2O5aut__lMMyD4mAd9Or7sXH05KHfmFh_uHsvBNqXCq0YFsIY4dDwpkla2pNrwAUwSbzF8kgnBDZ0S4GL7NVr_L-9UKvQlWg"

	headers = {
  'User-Agent': "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Mobile Safari/537.36",
  'Accept': "application/json, text/plain, */*",
  'Content-Type': "application/x-www-form-urlencoded",
  'sec-ch-ua-platform': "\"Android\"",
  'authorization': "Basic bnVsbA==",
  'sec-ch-ua': "\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"",
  'sec-ch-ua-mobile': "?1",
  'origin': "https://hi2.in",
  'sec-fetch-site': "same-origin",
  'sec-fetch-mode': "cors",
  'sec-fetch-dest': "empty",
  'referer': "https://hi2.in/",
  'accept-language': "ar-EG,ar;q=0.9,en-US;q=0.8,en;q=0.7",
  'priority': "u=1, i",
  'Cookie': "_ga=GA1.1.1459919734.1741347759; _ga_02VF9D5F26=GS1.1.1743697264.2.0.1743697264.0.0.0"
}

	response = requests.post(url, data=payload, headers=headers)
	if 'address already taken' in response.text:
		return False
	else:
		return True
	#print(response.text)
#hi('fsush')
def na():
	while True:
		abc='qwertyuioplkjhgfdsazxcvbnm'
		name = ''.join(random.choice(abc) for i in range(random.randrange(5,6)))
		email=name
		if hi(email):
			print('\033[1;31m'+email+'@hi2.in')
			if ins(email+'@hi2.in'):
				print('\033[1;32m'+email+'@hi2.in')
				open('ok-insta-hi2.txt','a').write(email+'@hi2.in'+'\n')
			else:
				print('\033[1;31m'+email+'@hi2.in')
		else:
			print('\033[1;31m'+email+'@hi2.in')
			
			
for _ in range(10):
    thread = threading.Thread(target=na).start()
	
	
	
