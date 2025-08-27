"""
main.py - Example script to read files from Google Public Drive Folder 
"""

import gdown
import config as cfg

# --- 1. Ordner-Link (öffentlich freigegeben) ---
GDRIVE_FOLDER_URL = cfg.gdrive_folder_url

# --- 2. Zielordner für Downloads ---
OUTPUT_DIR = "docs/pixel-images"

# --- 3. Download starten ---
def main():
    gdown.download_folder(GDRIVE_FOLDER_URL, output=OUTPUT_DIR, quiet=False, use_cookies=False)


if __name__ == '__main__':
    main()
