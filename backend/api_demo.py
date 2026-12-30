import requests

for url in ("https://api.ip.sb/ip", "https://ifconfig.me/ip", "https://ipinfo.io/ip"):
    try:
        ip = requests.get(url, timeout=10).text.strip()
        if ip:
            print(ip)
            break
    except requests.RequestException:
        continue
