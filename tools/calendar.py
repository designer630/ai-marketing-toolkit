"""Generate a CSV content calendar using Python's standard library."""
import argparse
import csv
from datetime import date, timedelta

def generate(start, count, interval):
    formats = ("Static", "Reel", "Carousel")
    for i in range(count):
        yield [(start + timedelta(days=i * interval)).isoformat(), formats[i % len(formats)], "", "", "Planned"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("start", type=date.fromisoformat)
    p.add_argument("--count", type=int, default=12)
    p.add_argument("--interval", type=int, default=2)
    p.add_argument("--output", default="calendar.csv")
    a = p.parse_args()
    if a.count < 1 or a.interval < 1:
        p.error("count and interval must be positive")
    with open(a.output, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Format", "Concept", "Objective", "Status"])
        w.writerows(generate(a.start, a.count, a.interval))

if __name__ == "__main__":
    main()
