# Sales Data Analysis

Generates fake sales data, then analyzes and visualizes total revenue by region.

## What it does

- `generate_sales_data.py` — creates 100 rows of fake sales records (`date`, `region`, `revenue`) and saves them to `sales.csv`. Regions are North, South, East, West, and Central; dates span Jan–Jun 2026.
- `plot_revenue_by_region.py` — loads `sales.csv`, sums revenue per region, prints the totals, and saves a bar chart to `chart.png`.

## Requirements

- Python 3
- pandas
- matplotlib

Install dependencies:

```bash
pip install pandas matplotlib
```

## Usage

Generate the data:

```bash
python3 generate_sales_data.py
```

This creates `sales.csv` in the current directory.

Analyze and plot:

```bash
python3 plot_revenue_by_region.py
```

This prints total revenue per region to the console and saves `chart.png`.

## Files

| File | Description |
|---|---|
| `generate_sales_data.py` | Generates `sales.csv` |
| `plot_revenue_by_region.py` | Reads `sales.csv`, prints totals, writes `chart.png` |
| `sales.csv` | Generated sales data (date, region, revenue) |
| `chart.png` | Bar chart of total revenue by region |
