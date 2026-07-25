# AffinityAnswers Internship Assignment

## Task 1

Scrape product details from MDComputers.

### Features

- Search products
- Extract Product Name
- Extract Price
- Extract Product URL
- Export to CSV

### Run

```bash
pip install -r requirements.txt
python mdcomputers_scraper.py --search "external harddrive"
```

---

## Task 2

Shell script that downloads the S&P 500 companies dataset and outputs:

- Company Name
- Headquarters Location
- Founded Year

sorted by founding year.

### Run

```bash
chmod +x company_sort.sh
./company_sort.sh
```

---

## Tech Stack

- Python
- BeautifulSoup
- Requests
- Bash
- Linux Utilities (curl, awk, sort)
