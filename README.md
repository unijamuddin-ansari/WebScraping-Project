# Product Web Scraper & Price Tracker

A Python-based automated web scraping tool that extracts product details (title, price, and image) from e-commerce web pages, downloads product images locally, and tracks prices against a target threshold.

## Key Features
- **Product Details Extraction:** Parses HTML using `BeautifulSoup` (`html.parser`) with fallback selectors (`h1`/`span` for titles and `price_color`/`span` for prices) and cleans numeric price values.
- **Automated Image Downloading:** Resolves relative image URLs using `urllib.parse.urljoin`, creates a `downloaded_images` folder automatically, sanitizes filenames, and saves product images as `.jpg`.
- **Target Price Monitoring:** Compares the extracted product price with a user-defined `target_price`.
- **Custom Headers & Error Handling:** Uses a `User-Agent` header to prevent request blocks and handles HTTP or parsing exceptions gracefully.

## Technologies Used
- **Language:** Python 3
- **Libraries:** `requests`, `beautifulsoup4`
- **Built-in Modules:** `os`, `urllib.parse`

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd WebScraping-Project
   ```

2. **Install required libraries:**
   ```bash
   pip install requests beautifulsoup4
   ```

3. **Run the script:**
   ```bash
   python main.py
   ```

## Project Structure
```text
WebScraping-Project/
├── main.py              # Core scraping, image download, and price comparison logic
├── downloaded_images/   # Auto-generated directory storing scraped product images
└── README.md            # Project documentation
```
