#!/usr/bin/env python3

import sys
import csv

# Column positions in the dataset
CATEGORY_INDEX = 23
REVENUE_INDEX = 33

# Read CSV records from standard input
reader = csv.reader(sys.stdin)

# Process each record
for row in reader:
    try:
        # Skip header or invalid rows
        if len(row) <= REVENUE_INDEX:
            continue

        if row[CATEGORY_INDEX].strip() == "category":
            continue

        category = row[CATEGORY_INDEX].strip()
        revenue = float(row[REVENUE_INDEX])

        # Emit category and revenue
        if category:
            print(f"{category}\t{revenue}")

    except (ValueError, IndexError, csv.Error):
        continue
