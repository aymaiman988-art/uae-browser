# UAE Spoofed Browser

Complete ready-to-use GitHub project for building `uae_browser.exe`.

## Files Included:
1. `uae_browser.py` — Main desktop app (Proxy + `Asia/Dubai` timezone + Dubai GPS `25.2048, 55.2708` + `en-AE` locale + WebRTC leak protection + saved profile).
2. `.github/workflows/build.yml` — GitHub Actions workflow jo cloud mein automatic `uae_browser.exe` build kar deta hai.
3. `install_chromium.bat` — Windows ke liye 1-click Chromium installer (sirf pehli dafa chalana hai).
4. `requirements.txt` — Python dependencies.

## GitHub se `.exe` Kaise Banayein:
1. Is zip ko extract karein aur saari files (`.github` folder samet) apne naye GitHub repo mein upload kar dein.
2. GitHub repo ke **Actions** tab mein jayein.
3. **"Build UAE Browser EXE"** workflow par click karein — 2-3 minute mein green tick aa jayega.
4. Neeche **Artifacts** section se **`UAE-Browser-Windows`** zip download kar lein — uske andar `uae_browser.exe` hogi.
5. Pehli dafa `install_chromium.bat` chala lein, uske baad seedha `uae_browser.exe` double-click karein!
