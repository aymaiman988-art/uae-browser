import tkinter as tk
from tkinter import messagebox
import threading
import os
from playwright.sync_api import sync_playwright

PROFILE_DIR = os.path.join(os.getcwd(), "uae_browser_profile")

def parse_proxy(raw_proxy, raw_user, raw_pass):
    raw_proxy = raw_proxy.strip()
    raw_user = raw_user.strip()
    raw_pass = raw_pass.strip()

    if not raw_proxy:
        return None

    # Support host:port:user:pass format directly
    scheme = "http://"
    clean_proxy = raw_proxy
    if raw_proxy.startswith("socks5://"):
        scheme = "socks5://"
        clean_proxy = raw_proxy[len("socks5://"):]
    elif raw_proxy.startswith("http://"):
        scheme = "http://"
        clean_proxy = raw_proxy[len("http://"):]
    elif raw_proxy.startswith("https://"):
        scheme = "https://"
        clean_proxy = raw_proxy[len("https://"):]

    parts = clean_proxy.split(":")
    if len(parts) == 4 and not raw_user and not raw_pass:
        host, port, user, pwd = parts
        return {
            "server": f"{scheme}{host}:{port}",
            "username": user,
            "password": pwd
        }

    proxy_config = {"server": f"{scheme}{clean_proxy}"}
    if raw_user and raw_pass:
        proxy_config["username"] = raw_user
        proxy_config["password"] = raw_pass
    return proxy_config

def launch_browser(proxy_raw, proxy_user, proxy_pass, start_url):
    try:
        proxy_config = parse_proxy(proxy_raw, proxy_user, proxy_pass)
        with sync_playwright() as p:
            context = p.chromium.launch_persistent_context(
                user_data_dir=PROFILE_DIR,
                headless=False,
                proxy=proxy_config,
                locale="en-AE",
                timezone_id="Asia/Dubai",
                geolocation={"latitude": 25.2048, "longitude": 55.2708},
                permissions=["geolocation"],
                viewport={"width": 1280, "height": 720},
                args=[
                    "--disable-blink-features=AutomationControlled",
                    "--force-webrtc-ip-handling-policy=disable_non_proxied_udp",
                    "--webrtc-ip-handling-policy=disable_non_proxied_udp",
                    "--lang=en-AE"
                ]
            )

            context.add_init_script("""
                Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
                Object.defineProperty(navigator, 'language', { get: () => 'en-AE' });
                Object.defineProperty(navigator, 'languages', { get: () => ['en-AE', 'en-US', 'en', 'ar-AE'] });
            """)

            page = context.pages[0] if context.pages else context.new_page()
            target_url = start_url.strip() if start_url.strip() else "https://whoer.net"
            if not target_url.startswith("http"):
                target_url = "https://" + target_url
            page.goto(target_url, timeout=60000)

            page.wait_for_event("close", timeout=0)
            context.close()
    except Exception as e:
        root.after(0, lambda: messagebox.showerror("Error", f"Browser launch nahi hua:\n{e}"))

def on_launch_click():
    proxy_raw = entry_proxy.get()
    proxy_user = entry_user.get()
    proxy_pass = entry_pass.get()
    start_url = entry_url.get()

    threading.Thread(
        target=launch_browser,
        args=(proxy_raw, proxy_user, proxy_pass, start_url),
        daemon=True
    ).start()

root = tk.Tk()
root.title("UAE Spoofed Browser")
root.geometry("450x360")
root.resizable(False, False)

tk.Label(root, text="UAE Spoofed Browser (Dubai / UTC+4)", font=("Arial", 13, "bold")).pack(pady=10)

tk.Label(root, text="Proxy (host:port YA host:port:user:pass YA socks5://...):").pack(anchor="w", padx=20)
entry_proxy = tk.Entry(root, width=54)
entry_proxy.pack(padx=20, pady=3)

tk.Label(root, text="Proxy Username (optional agar upar na diya ho):").pack(anchor="w", padx=20)
entry_user = tk.Entry(root, width=54)
entry_user.pack(padx=20, pady=3)

tk.Label(root, text="Proxy Password (optional agar upar na diya ho):").pack(anchor="w", padx=20)
entry_pass = tk.Entry(root, width=54, show="*")
entry_pass.pack(padx=20, pady=3)

tk.Label(root, text="Start Website URL:").pack(anchor="w", padx=20)
entry_url = tk.Entry(root, width=54)
entry_url.insert(0, "https://whoer.net")
entry_url.pack(padx=20, pady=3)

tk.Button(
    root,
    text="Launch UAE Browser",
    command=on_launch_click,
    bg="#1b7a3d",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=24,
    pady=8
).pack(pady=18)

tk.Label(
    root,
    text="Timezone: Asia/Dubai | GPS: 25.2048, 55.2708 | Locale: en-AE",
    font=("Arial", 8),
    fg="#555555"
).pack(pady=2)

root.mainloop()
