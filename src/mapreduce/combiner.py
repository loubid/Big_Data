
#!/usr/bin/env python3
import sys

# Initialize the current category and revenue
current_category = None
current_revenue = 0.0

# Read Mapper output from standard input
for line in sys.stdin:
    try:
        category, revenue = line.strip().split("\t")
        revenue = float(revenue)

        # Accumulate revenue for the same category
        if category == current_category:
            current_revenue += revenue
        else:
            # Output the previous category result
            if current_category is not None:
                print(f"{current_category}\t{current_revenue:.2f}")

            current_category = category
            current_revenue = revenue

    except ValueError:
        continue

# Output the last category
if current_category is not None:
    print(f"{current_category}\t{current_revenue:.2f}")
