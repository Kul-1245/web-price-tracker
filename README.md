# 🛒 Web Price Tracker

A clean, modular Python CLI tool to monitor e-commerce product prices
and get alerted when a price drops below your target.

---

## 📁 Project Structure

```
web_price_tracker/
├── tracker/
│   ├── __init__.py       # Package metadata
│   ├── scraper.py        # HTML fetching & parsing
│   ├── alert.py          # Price comparison & alert display
│   └── storage.py        # CSV price history logging
├── main.py               # CLI entry point
├── requirements.txt      # Dependencies
└── README.md
```

---

## ⚙️ Installation

```bash
# Clone the repo
git clone https://github.com/yourname/web_price_tracker.git
cd web_price_tracker

# (Optional) Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🚀 Usage

```bash
python main.py <URL> <TARGET_PRICE> [OPTIONS]
```

### Arguments

| Argument        | Description                                              |
|-----------------|----------------------------------------------------------|
| `URL`           | Product page URL to monitor                              |
| `TARGET_PRICE`  | Float – alert fires when `current_price < TARGET_PRICE`  |

### Options

| Flag                        | Description                              | Default              |
|-----------------------------|------------------------------------------|----------------------|
| `--price-selector SELECTOR` | CSS selector for the price element       | `.price`             |
| `--title-selector SELECTOR` | CSS selector for the product title       | `h1`                 |
| `--log`                     | Save each check to a CSV log file        | off                  |
| `--log-file FILE`           | Custom path for the CSV log              | `price_history.csv`  |

---

## 🔍 Finding CSS Selectors

1. Open the product page in your browser.
2. Right-click the price or title → **Inspect**.
3. Identify a unique CSS class or ID.
4. Pass it via `--price-selector "span.a-price-whole"`.

---

## 🧪 Example

```bash
python main.py "https://example-shop.com/product/headphones" 49.99 \
    --price-selector "span.price-current" \
    --title-selector "h1.product-title" \
    --log
```

### Output (price dropped):

```
=======================================================
  🔍  WEB PRICE TRACKER – RESULT
=======================================================
  Product      : Sony WH-1000XM5 Wireless Headphones
  Current Price: 44.95
  Target Price : 49.99
=======================================================
  🚨  ALERT: Price dropped by 5.04!
  💰  Now is a good time to buy!
=======================================================
[LOG] Price record saved → price_history.csv
```

---

## ⏰ Scheduling Automated Checks

**Linux/macOS (cron)** – every 30 minutes:

```bash
*/30 * * * * /usr/bin/python3 /path/to/main.py "https://..." 49.99 --price-selector "span.price" --log
```

**Windows (Task Scheduler):**

```
python C:\path\to\main.py "https://..." 49.99 --log
```

---

## ⚠️ Limitations

- Works on **static HTML** pages only. JS-rendered prices require Selenium or Playwright.
- Respect the site's `robots.txt` and Terms of Service.
- Use reasonable intervals; avoid aggressive scraping.

---

## 📄 License

MIT – free to use and extend.
