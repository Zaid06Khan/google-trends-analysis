# Google Trends Analysis Tool

A command-line tool to fetch, analyze, and visualize Google Trends data using [pytrends](https://github.com/GeneralMills/pytrends). Compare search interest across keywords over time, by region, and explore rising related queries.

---

## Features

- **Interest Over Time** — line chart of search interest for 1–5 keywords
- **Regional Heatmap** — top countries/regions compared side by side
- **Rising Related Queries** — bar charts of breakout queries per keyword
- Saves all charts as PNG files to `./output/`
- Fully configurable via CLI flags

---

## Setup

**Requirements:** Python 3.10+

```bash
# 1. Clone or download the project
cd my-project

# 2. Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Usage

### Default demo (Python vs JavaScript vs Rust, past 12 months)

```bash
python main.py
```

### Custom keywords

```bash
python main.py -k "ChatGPT" "Gemini" "Copilot"
```

### Custom timeframe and region

```bash
python main.py -k "React" "Vue" "Angular" -t "today 3-m" -r "US"
```

### Specific date range

```bash
python main.py -k "Bitcoin" "Ethereum" -t "2023-01-01 2024-01-01"
```

### Skip related queries (faster)

```bash
python main.py --no-rising
```

### All options

```
usage: trends [-h] [-k KEYWORD [KEYWORD ...]] [-t TIMEFRAME] [-r GEO] [--top-n TOP_N] [--no-rising]

options:
  -k, --keywords    1–5 keywords to compare (default: Python JavaScript Rust)
  -t, --timeframe   Time range (default: today 12-m)
  -r, --region      ISO country code, e.g. US, GB (default: worldwide)
  --top-n           Top N regions in heatmap (default: 20)
  --no-rising       Skip related/rising queries
```

---

## Results

Default run: **Python vs JavaScript vs Rust**, worldwide, past 12 months (53 weekly data points, 226 regions).

| Keyword | Avg Interest | Peak |
|---|---|---|
| Python | 71.6 | 100 |
| JavaScript | 13.0 | 20 |
| Rust | 21.3 | 31 |

> Interest is normalized 0–100 relative to the peak query within the selected timeframe and region, so these numbers reflect *relative* popularity, not absolute search volume.

### Interest Over Time

Python dominates throughout the year, consistently above 70, with a notable peak hitting 100. JavaScript and Rust track much lower — JavaScript around 13 on average and Rust around 21 — but both show steady, stable interest with no sharp drop-offs.

### Regional Heatmap

Across 226 countries and territories, Python leads in nearly every region. Rust shows relatively stronger interest in parts of East Asia and Europe. JavaScript's lower score is partly a normalization effect — Python's dominance compresses the other keywords' values on a shared scale.

### Rising Related Queries

Each keyword's rising queries reveal what people are searching *alongside* it. Python's rising terms tend to cluster around frameworks and tools (e.g. machine learning libraries, web frameworks). Rust's rising queries reflect growing adoption in systems programming and WebAssembly. JavaScript's rising terms track frontend framework activity.

---

## Output

Charts are saved to the `output/` directory:

| File | Description |
|------|-------------|
| `output/interest_over_time.png` | Line chart of weekly search interest across the timeframe |
| `output/regional_heatmap.png` | Heatmap of the top 20 countries/regions by total interest |
| `output/rising_queries.png` | Horizontal bar charts of breakout related queries per keyword |

### Screenshots

| Interest Over Time | Regional Heatmap | Rising Queries |
|---|---|---|
| ![Interest Over Time](output/interest_over_time.png) | ![Regional Heatmap](output/regional_heatmap.png) | ![Rising Queries](output/rising_queries.png) |

---

## Project Structure

```
my-project/
├── main.py          # CLI entry point (argparse)
├── analysis.py      # Data fetching and analysis via pytrends
├── visualize.py     # Chart generation (matplotlib/seaborn)
├── requirements.txt
├── .gitignore
├── README.md
└── output/          # Generated PNG charts (git-ignored)
```

---

## Notes

- Google Trends API has rate limits. If you get errors, wait a few minutes and retry.
- Use `--no-rising` to halve the number of API requests.
- Interest values are normalized 0–100 relative to the peak within the selected timeframe.
