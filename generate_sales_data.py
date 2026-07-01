import csv
import random
from datetime import date, timedelta

REGIONS = ["North", "South", "East", "West", "Central"]
NUM_ROWS = 100
START_DATE = date(2026, 1, 1)
DATE_RANGE_DAYS = 180

random.seed(42)

def random_date():
    offset = random.randint(0, DATE_RANGE_DAYS)
    return START_DATE + timedelta(days=offset)

def random_revenue():
    return round(random.uniform(100.0, 10000.0), 2)

def generate_rows(n):
    rows = []
    for _ in range(n):
        rows.append({
            "date": random_date().isoformat(),
            "region": random.choice(REGIONS),
            "revenue": random_revenue(),
        })
    rows.sort(key=lambda r: r["date"])
    return rows

def main():
    rows = generate_rows(NUM_ROWS)
    with open("sales.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "region", "revenue"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to sales.csv")

if __name__ == "__main__":
    main()
