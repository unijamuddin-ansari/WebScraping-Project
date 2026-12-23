import os, requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def scrape_product(url, target_price):
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        res = requests.get(url, headers=headers)
        if res.status_code != 200: return
    except:
        return
    
    soup = BeautifulSoup(res.content, 'html.parser')
    
    # 1. Details Extract
    try:
        title = (soup.find('h1') or soup.find('span')).text.strip()
        price_str = (soup.find('p', class_='price_color') or soup.find('span')).text
        price = float("".join(c for c in price_str if c.isdigit() or c == '.'))
        img_url = urljoin(url, soup.find('img')['src'])
    except:
        return
    
    # 2. Image Download
    os.makedirs("downloaded_images", exist_ok=True)
    clean_title = "".join(c for c in title if c.isalnum())[:10]
    img_path = f"downloaded_images/{clean_title}.jpg"
    try:
        with open(img_path, 'wb') as f:
            f.write(requests.get(img_url).content)
    except:
        img_path = "Failed to download"
        
    # 3. Price Compare
    diff = price - target_price
    comp = f"Above target by {diff:.2f}" if diff > 0 else f"Below target by {abs(diff):.2f}"
    
    # Output
    print(f"\nTitle: {title}\nPrice: {price}\nImg: {img_url}\nSaved: {img_path}\nStatus: {comp}")

# Multiple URLs
urls = [
    "https://toscrape.com",
    "https://toscrape.com"
]

for target_url in urls:
    scrape_product(target_url, target_price=40.0)