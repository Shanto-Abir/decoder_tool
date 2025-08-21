import os
import sys
import base64
import zlib
import marshal
import re
from colorama import Fore, Style, init

# ----------------- CONFIG ----------------- #
APPROVAL_PASSWORD = "1234"   # আপনার নিজের পাসওয়ার্ড
NAME = "DECODE MASTER"
LOGO = r"""
██████╗ ███████╗ ██████╗  ██████╗ ██████╗ ██████╗ 
██╔══██╗██╔════╝██╔═══██╗██╔═══██╗██╔══██╗██╔══██╗
██║  ██║█████╗  ██║   ██║██║   ██║██████╔╝██║  ██║
██║  ██║██╔══╝  ██║   ██║██║   ██║██╔═══╝ ██║  ██║
██████╔╝███████╗╚██████╔╝╚██████╔╝██║     ██████╔╝
╚═════╝ ╚══════╝ ╚═════╝  ╚═════╝ ╚═╝     ╚═════╝ 
"""
# ------------------------------------------ #

# Init colorama
init(autoreset=True)

# ---------------- APPROVAL ---------------- #
def approve():
    print(Fore.GREEN + LOGO)
    print(Fore.GREEN + f"       🔓 Welcome {NAME} 🔓")
    pwd = input(Fore.CYAN + "\n[?] Enter Password for Approval: ")
    if pwd != APPROVAL_PASSWORD:
        print(Fore.RED + "[x] Wrong Password! Access Denied.")
        sys.exit(1)

# ---------------- DECODERS ---------------- #
def decode_base64(encoded_str):
    return base64.b64decode(encoded_str).decode()

def decode_zlib_base64(encoded_str):
    return zlib.decompress(base64.b64decode(encoded_str)).decode()

def decode_powerful(encoded_str):
    return marshal.loads(zlib.decompress(base64.b64decode(encoded_str)))

def detect_and_decode(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if "base64.b64decode" in content and "zlib.decompress" in content and "marshal.loads" in content:
        print(Fore.YELLOW + "[*] Detected Powerful Encode (Marshal+Zlib+Base64)")
        data = re.findall(r"b64decode\('([^']+)'", content)[0]
        decoded = decode_powerful(data)
        return decoded

    elif "zlib.decompress" in content:
        print(Fore.YELLOW + "[*] Detected Zlib+Base64 Encode")
        data = re.findall(r"b64decode\('([^']+)'", content)[0]
        return decode_zlib_base64(data)

    elif "base64.b64decode" in content:
        print(Fore.YELLOW + "[*] Detected Base64 Encode")
        data = re.findall(r"b64decode\('([^']+)'", content)[0]
        return decode_base64(data)

    elif "marshal.loads" in content:
        print(Fore.YELLOW + "[*] Detected Marshal Encode")
        data = re.findall(r"loads\((.*)\)", content)[0]
        return marshal.loads(eval(data))

    else:
        print(Fore.RED + "[x] Unknown or Unsupported Encoding!")
        return None

# ---------------- MAIN ---------------- #
def main():
    approve()
    file_path = input(Fore.CYAN + "\n[?] Enter Encoded Python file path: ").strip()
    if not os.path.exists(file_path):
        print(Fore.RED + "[x] File not found!")
        return

    decoded = detect_and_decode(file_path)
    if decoded:
        with open("decoded_output.py", "w", encoding="utf-8") as f:
            if isinstance(decoded, str):
                f.write(decoded)
            else:
                f.write("# Decompiled Code Object (marshal)\n")
                f.write(str(decoded))
        print(Fore.GREEN + f"\n[✔] Decoded file saved successfully → decoded_output.py")

if __name__ == "__main__":
    main()