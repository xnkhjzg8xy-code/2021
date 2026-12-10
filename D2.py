import webbrowser
webbrowser.open('https://t.me/pytho2n')
import sys, os, requests, string, random, time, json, hashlib, subprocess, base64, uuid, secrets, httpx, user_agent, h2
from threading import Thread, Lock
from random import choice
from user_agent import generate_user_agent
from hashlib import md5
from bs4 import BeautifulSoup
from faker import Faker
import pyfiglet
from rich.console import Console
from cfonts import render, say
b = random.randint(5,208)
bo = f'\x1b[38;5;{b}m'
ED='\x1b[38;5;208m'
BLUE = '\033[94m'
Z = '\033[1;31m' 
YELLOW = '\033[1;33m' 
O = '\033[2;31m' 
F = '\033[2;32m' 
A = '\033[2;34m'
C = '\033[2;35m' 
M = '\033[2;36m'
Y = '\033[1;34m' 
Z1 = '\033[2;31m' 
F = '\033[2;32m' 
A = '\033[2;34m'
C = '\033[2;35m' 
B = '\033[2;36m'
Y = '\033[1;34m' 
B="\033[1;30m" 
R="\033[1;31m" 
G="\033[1;32m" 
Y="\033[1;33m" 
Bl="\033[1;34m" 
P="\033[1;35m" 
C="\033[1;36m" 
W="\033[1;37m" 
Z = '\033[1;31m' 
X = '\033[1;33m' 
Z1 = '\033[2;31m' 
F = '\033[2;32m' 
A = '\033[2;34m'
Y = '\033[1;34m' 
M = '\x1b[1;37m'
U = '\x1b[1;37m'
X = '\033[1;33m' 
Y = '\033[1;34m' 
M = '\x1b[1;37m'
S = '\033[1;33m'
R = '\033[1;31m' 
F = '\033[2;32m' 
C = "\033[1;97m" 
B = '\033[2;36m'
Y = '\033[1;34m' 
J = '\033[2;36m'
N = '\033[1;37m'
GRY =   '\x1b[38;5;46m'
red = "\033[1m\033[31m"
green = "\033[1m\033[32m"
yellow = "\033[1m\033[33m"
blue = "\033[1m\033[34m"
cyan = "\033[1m\033[36m"
magenta = "\033[1m\033[35m"
white = "\033[1m\033[37m"
orange = "\033[1m\033[38;5;208m"
reset = "\033[0m"
import json
import os
os.system("pip install aras1")
import aras1
os.system('clear')
aras1.arasDecinsta()
token = input(" token: ")
print()
ID = input(" iD: ")
webbrowser.open('https://t.me/pytho2n')
os.system("clear")
used_usernames = set()
lock = Lock()
hit = 0
badig = 0
badmil = 0
goodig = 0
bad_user = 0
dead = 0
fake = Faker()

def stat():
    global hit, badig, badmil
    hits = hit
    bad_insta = badig
    bad_mail = badmil
    status = f"\r{orange}╭─ Hits: {hits}  │  Bad Insta: {bad_insta}  │  Bad Mail: {bad_mail} ─╮\r"
    sys.stdout.write(status)
    sys.stdout.flush()

def generate_android_ua():
    devices = [
        {"brand": "samsung", "model": "SM-G973F", "device": "beyond1", "board": "exynos9820", "cpu": "exynos9820"},
        {"brand": "samsung", "model": "SM-A536B", "device": "a53x", "board": "s5e8825", "cpu": "exynos1280"},
        {"brand": "samsung", "model": "SM-S918B", "device": "dm1q", "board": "kalama", "cpu": "qcom"},
        {"brand": "Google", "model": "Pixel 6", "device": "raven", "board": "raven", "cpu": "gs101"},
        {"brand": "Google", "model": "Pixel 7", "device": "panther", "board": "panther", "cpu": "gs201"},
        {"brand": "Xiaomi", "model": "M2102J20SG", "device": "ares", "board": "mt6893", "cpu": "mtk"},
        {"brand": "Xiaomi", "model": "Redmi Note 10", "device": "sweet", "board": "sm6150", "cpu": "qcom"},
        {"brand": "OnePlus", "model": "ONEPLUS A6003", "device": "OnePlus6", "board": "sdm845", "cpu": "qcom"},
        {"brand": "OPPO", "model": "CPH2371", "device": "OP4F1F", "board": "mt6893", "cpu": "mtk"},
        {"brand": "HUAWEI", "model": "ELE-L29", "device": "HWELE", "board": "kirin980", "cpu": "hisilicon"},
    ]
    
    device = random.choice(devices)
    
    android_version = random.choice(["10", "11", "12", "13", "14"])
    api_level = {"10": "29", "11": "30", "12": "31", "13": "33", "14": "34"}[android_version]
    dpi = random.choice(["320", "360", "394", "411", "420", "440", "450", "480"])
    width = random.choice(["720", "1080", "1440"])
    height = random.choice(["1520", "1600", "2280", "2340", "2400", "2560", "3200"])
    instagram_ver = f"{random.randint(280, 340)}.0.0.{random.randint(10, 40)}.{random.randint(80, 150)}"
    locale = random.choice(["en_US", "en_GB", "ar_SA"])
    random_num = random.randint(300000000, 400000000)
    
    ua = (f"Instagram {instagram_ver} Android ({api_level}/{android_version}; "
          f"{dpi}dpi; {width}x{height}; {device['brand']}; {device['model']}; "
          f"{device['device']}; {device['board']}; {locale}; {random_num})")
    return ua
    
def info(user):
    global hit
    hit += 1
    stat()
    try:
        msg = f'''
•⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊•
email: {user}
•⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊⚊•
• تم فك من اراس : @W4_M4
• قناة المفكك : @pytho2n
'''
        with open('hits-Byaras.txt', 'a') as ff:
            ff.write(f'{msg}\n')
        try:
            requests.get(f"https://api.telegram.org/bot{token}/sendMessage?chat_id={ID}&text={msg}")
        except:
            pass
    except:
        pass            

def rest(email):
    global badig, hit, badmil
    try:
        stat()
        
        pp = '0' 
        if pp == '0':            	
            url = "https://i.instagram.com/api/v1/users/check_email/"   
            response = httpx.Client(http2=True).post(url, data=f"email={email}", headers={'User-Agent': "Instagram 166.0.0.30.120 Android (30/11; 1440dpi; 2560x1440; samsung; SM-G973F; x86_64; tablet; en_US; kirin)", 'content-type': "application/x-www-form-urlencoded; charset=UTF-8"})
            
            if 'email_is_taken' in response.text:
                info(email)
                stat()
            else:
                badig += 1
                stat()
    except Exception as e:
        pass
            
def aras():    
    while True:
        
        araspython = fake.user_name()
        
        
        with lock:
            if araspython in used_usernames:
                continue
            used_usernames.add(araspython)
        
        
        email = araspython + "@yopmail.com"
        rest(email)


for _ in range(10):
    Thread(target=aras).start()
