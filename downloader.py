import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import quote

# ===== CONFIG =====
SEARCH_TEXT = "bangladeshi 1000 taka note image"        # <-- change this
FOLDER_NAME = "data/notes/1000"     # <-- change this
NUM_IMAGES = 30
# ==================

os.makedirs(FOLDER_NAME, exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0"
}

query = quote(SEARCH_TEXT)
url = f"https://www.google.com/search?q={query}&tbm=isch"

response = requests.get(url, headers=headers, timeout=20)
soup = BeautifulSoup(response.text, "html.parser")

image_urls = []

for img in soup.find_all("img"):
    src = img.get("src")
    if src and src.startswith("http"):
        image_urls.append(src)

image_urls = image_urls[:NUM_IMAGES]

for idx, img_url in enumerate(image_urls):
    try:
        img_data = requests.get(img_url, headers=headers, timeout=20).content
        file_path = os.path.join(FOLDER_NAME, f"{idx + 1}.jpg")
        with open(file_path, "wb") as f:
            f.write(img_data)
        print(f"Downloaded: {file_path}")
    except Exception as e:
        print(f"Skipped {idx + 1}: {e}")

print("Download complete.")
