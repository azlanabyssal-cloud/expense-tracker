# expense tracker
# saves all expenses to a csv file
# can also show monthly summaries and a bar chart in the terminal
# the bar chart part was the most fun to figure out

import csv
import os
from datetime import date, datetime

EXPENSES_FILE = "expenses.csv"

# these are the columns in the csv
COLUMNS = ["date", "amount", "category", "note"]


def setup_file():
    # create the file with headers if it doesnt exist yet
    if not os.path.exists(EXPENSES_FILE):
        f = open(EXPENSES_FILE, "w", newline="")
        writer = csv.writer(f)
        writer.writerow(COLUMNS)
        f.close()


def load_expenses():
    setup_file()
    expenses = []
    f = open(EXPENSES_FILE, "r")
    reader = csv.DictReader(f)
    for row in reader:
        expenses.append(row)
    f.close()
    return expenses


def save_all(expenses):
    f = open(EXPENSES_FILE, "w", newline="")
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(expenses)
    f.close()


def add_expense(expenses):
    print("\n-- add expense --")

    # default to todays date if they just press enter
    today = date.today().strftime("%Y-%m-%d")
    date_input = input("date (YYYY-MM-DD) or press enter for today: ").strip()

    if date_input == "":
        date_input = today
    else:
        # check the format is correct
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
        except:
            print("wrong date format, using today instead")
            date_input = today

    amount_input = input("amount spent: ").strip()
    try:
        amount = float(amount_input)
    except:
        print("thats not a valid number")
        return expenses

    if amount <= 0:
        print("amount has to be greater than 0")
        return expenses

    print("categories: Food | Transport | Shopping | Entertainment | Bills | Other")
    category = input("category: ").strip()
    if category == "":
        category = "Other"

    note = input("note (press enter to skip): ").strip()

    new_expense = {
        "date": date_input,
        "amount": str(amount),
        "category": category,
        "note": note
    }

    expenses.append(new_expense)
    save_all(expenses)
    print("expense added!")
    return expenses


def view_all(expenses):
    if len(expenses) == 0:
        print("no expenses saved yet")
        return

    print("")
    print("date         amount     category        note")
    print("----         ------     --------        ----")

    for e in expenses:
        d = e["date"].ljust(12)
        a = str(round(float(e["amount"]), 2)).ljust(10)
        c = e["category"].ljust(16)
        n = e["note"]
        print(d + " " + a + " " + c + " " + n)

    print("")


def monthly_summary(expenses):
    if len(expenses) == 0:
        print("no expenses to summarise")
        return

    try:
        month = int(input("enter month number (1-12): "))
        year = int(input("enter year (e.g. 2025): "))
    except:
        print("invalid input")
        return

    # filter only expenses from that month and year
    filtered = []
    for e in expenses:
        e_date = datetime.strptime(e["date"], "%Y-%m-%d")
        if e_date.month == month and e_date.year == year:
            filtered.append(e)

    if len(filtered) == 0:
        print("no expenses found for that month")
        return

    # add up totals per category
    category_totals = {}
    grand_total = 0

    for e in filtered:
        cat = e["category"]
        amt = float(e["amount"])
        grand_total += amt

        if cat not in category_totals:
            category_totals[cat] = 0
        category_totals[cat] += amt

    # print the summary
    month_label = datetime(year, month, 1).strftime("%B %Y")
    print("")
    print("===== " + month_label + " Summary =====")
    print("total spent: " + str(round(grand_total, 2)))
    print("")
    print("breakdown by category:")
    for cat in category_totals:
        print("  " + cat + ": " + str(round(category_totals[cat], 2)))

    print("")
    show_bar_chart(category_totals)


def show_bar_chart(category_totals):
    # find the highest amount so we can scale the bars
    max_amount = 0
    for cat in category_totals:
        if category_totals[cat] > max_amount:
            max_amount = category_totals[cat]

    # bars are max 35 # characters wide
    max_bar_size = 35

    print("-- bar chart --")
    print("")

    for cat in category_totals:
        amount = category_totals[cat]

        # scale the bar length relative to the biggest category
        bar_length = int((amount / max_amount) * max_bar_size)
        bar = "#" * bar_length

        # ljust pads the label so all bars start at the same position
        label = cat.ljust(16)
        amount_label = str(round(amount, 2))

        print(label + "| " + bar + "  " + amount_label)

    print("")


def export_csv(expenses):
    if len(expenses) == 0:
        print("nothing to export")
        return

    filename = input("enter export filename (e.g. june_expenses.csv): ").strip()
    if filename == "":
        filename = "exported_expenses.csv"
    if not filename.endswith(".csv"):
        filename = filename + ".csv"

    f = open(filename, "w", newline="")
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    writer.writerows(expenses)
    f.close()

    print("exported " + str(len(expenses)) + " expenses to " + filename)


# ------- program starts here -------

expenses = load_expenses()

print("=========================================")
print("           Expense Tracker               ")
print("=========================================")
print("your expenses are saved to a csv file :)")

while True:
    print("\n--- MENU ---")
    print("1. add expense")
    print("2. view all expenses")
    print("3. monthly summary + bar chart")
    print("4. export to csv")
    print("5. quit")

    choice = input("\nchoose (1-5): ")

    if choice == "1":
        expenses = add_expense(expenses)

    elif choice == "2":
        view_all(expenses)

    elif choice == "3":
        monthly_summary(expenses)

    elif choice == "4":
        export_csv(expenses)

    elif choice == "5":
        print("bye!")
        break

    else:
        print("pick a number from 1 to 5")
