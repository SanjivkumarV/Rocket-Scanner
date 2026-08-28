import requests
import sys
from concurrent.futures import ThreadPoolExecutor

# Banner
print("""
  ____            _        _     ____
 |  _ \ ___   ___| | _____| |_  / ___|  ___ __ _ _ __  _ __   ___ _ __
 | |_) / _ \ / __| |/ / _ \ __| \___ \ / __/ _` | '_ \| '_ \ / _ \ '__|
 |  _ < (_) | (__|   <  __/ |_   ___) | (_| (_| | | | | | | |  __/ |
 |_| \_\___/ \___|_|\_\___|\__| |____/ \___\__,_|_| |_|_| |_|\___|_|
 A Fast Web Path Scanner
""")

def scan_path(args):
    url, path = args
    full_url = f"{url.rstrip('/')}/{path.strip()}"
    try:
        r = requests.get(full_url, timeout=5, headers={"User-Agent": "Rocket-Scanner"})
        if r.status_code in [200, 301, 302, 403]:
            print(f"[{r.status_code}] Found: {full_url}")
    except:
        pass

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py https://example.com")
        return

    target = sys.argv[1]
    print(f"[*] Scanning: {target}")

    # छोटी wordlist - बाद में बड़ी लगा सकते हो
    wordlist = ["admin", "login", "dashboard", "api", "robots.txt", "sitemap.xml", "admin.php", "wp-admin", ".git", ".env"]

    # आप चाहो तो payloads.txt से भी wordlist लोड कर सकते हो
    try:
        with open("payloads.txt", "r") as f:
            wordlist = [line.strip() for line in f if line.strip()]
    except:
        pass

    tasks = [(target, p) for p in wordlist]
    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(scan_path, tasks)

    print("[*] Scan Complete!")

if __name__ == "__main__":
    main()
