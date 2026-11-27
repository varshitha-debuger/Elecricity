    }


def get_positive_integer(prompt):
    """Read and validate a positive whole number from the user."""
    while True:
        try:
            value = int(input(prompt))
            if value < 0:
                print("Please enter zero or a positive number.")
            else:
                return value
        except ValueError:
            print("Invalid input. Enter a whole number.")


def get_months():
    """Collect monthly consumption readings from the user."""
    while True:
        count = get_positive_integer("How many months do you want to compare? ")
        if count >= 2:
            break
        print("Enter at least 2 months to compare.")

    records = []
    for month_number in range(1, count + 1):
        month = input(f"Enter month {month_number} name (for example, January): ").strip()
        while month == "":
            print("Month name cannot be empty.")
            month = input(f"Enter month {month_number} name: ").strip()

        units = get_positive_integer(f"Enter electricity units used in {month}: ")
        records.append({"month": month, "bill": calculate_bill(units)})

    return records


def display_bills(records):
    """Display a detailed bill for every month."""
    print("\n" + "=" * 76)
    print("                 PROGRESSIVE ELECTRICITY BILL SUMMARY")
    print("=" * 76)
    print(f"{'Month':<14}{'Units':>8}{'Energy':>12}{'Fixed':>10}"
          f"{'Surcharge':>12}{'Rebate':>10}{'Total (Rs.)':>14}")
    print("-" * 76)

    for record in records:
        bill = record["bill"]
        print(f"{record['month']:<14}{bill['units']:>8}"
              f"{bill['energy_charge']:>12.2f}{bill['fixed_charge']:>10.2f}"
              f"{bill['surcharge']:>12.2f}{bill['rebate']:>10.2f}"
              f"{bill['total']:>14.2f}")

    print("=" * 76)


def compare_bills(records):
    """Compare consecutive months and identify unusually large increases."""
    print("\nMONTH-TO-MONTH COMPARISON")
    print("-" * 60)

    highest_record = max(records, key=lambda item: item["bill"]["total"])
    lowest_record = min(records, key=lambda item: item["bill"]["total"])

    print(f"Highest bill: {highest_record['month']} - "
          f"Rs. {highest_record['bill']['total']:.2f}")
    print(f"Lowest bill : {lowest_record['month']} - "
          f"Rs. {lowest_record['bill']['total']:.2f}")

    unusual_found = False

    for index in range(1, len(records)):
        previous = records[index - 1]
        current = records[index]

        old_total = previous["bill"]["total"]
        new_total = current["bill"]["total"]
        difference = new_total - old_total

        if old_total > 0:
            percentage_change = (difference / old_total) * 100
        else:
            percentage_change = 0.0

        print(f"{previous['month']} to {current['month']}: "
              f"{'increase' if difference >= 0 else 'decrease'} of "
              f"Rs. {abs(difference):.2f} ({percentage_change:.1f}%)")

        if (difference >= MINIMUM_INCREASE_RUPEES and
                percentage_change >= UNUSUAL_INCREASE_PERCENT):
            print("  ALERT: Unusual bill increase detected.")
            unusual_found = True

    if not unusual_found:
        print("No unusual increases were detected using the configured limits.")


def main():
    print("PROGRESSIVE ELECTRICITY BILLING SYSTEM")
    print("Note: The tariff values in this program are illustrative.\n")

    records = get_months()
    display_bills(records)
    compare_bills(records)

    print("\nConclusion:")
    print("Bills were calculated using progressive slabs, fixed charges,")
    print("a surcharge, and an eligible rebate. Monthly totals were compared")
    print("to identify unusually large increases.")


if __name__ == "__main__":
    main()

