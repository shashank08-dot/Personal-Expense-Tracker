# STEP 1
import csv
import os
from datetime import datetime
from collections import defaultdict

CSV_FILE = "expenses.csv" # to store everthing in a file called expenses.csv
HEADERS = ["id", "date", "category", "description", "amount", "payment_method"] #column names

# Create CSV if not exists
def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

def read_expenses():
    """Read all expenses as a list of dicts or dictionary"""
    init_csv()
    rows = []
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

#Add Expense
def get_next_id(rows):
    if not rows:
        return 1
    return max(int(r["id"]) for r in rows) + 1

def valid_date(s):
    try:
        d = datetime.strptime(s, "%Y-%m-%d")
        return d.strftime("%Y-%m-%d")
    except:
        return None

def valid_amount(s):
    try:
        return f"{float(s):.2f}"
    except:
        return None

def add_expense():
    print("\nAdd Expense")
    date = input("Date (YYYY-MM-DD): ").strip()
    date = valid_date(date)
    if not date:
        print("❌ Invalid date format.")
        return

    category = input("Category (Food, Travel, etc): ").strip() or "Misc"
    description = input("Description: ").strip() or "-"
    amount = input("Amount: ").strip()
    amount = valid_amount(amount)
    if not amount:
        print("❌ Invalid amount.")
        return

    payment_method = input("Payment Method (Cash, UPI, Card): ").strip() or "-"

    rows = read_expenses()
    new_id = get_next_id(rows)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([new_id, date, category, description, amount, payment_method])

    print(f"✅ Added expense with id={new_id}\n")
 
#List expenses
def list_expenses():
    rows = read_expenses()
    if not rows:
        print("No expenses found.")
        return
    print("\nID | Date | Category  | Amount  | Payment Method | Description")
    print("-"*65)
    for r in rows:
        print(f'{r["id"]:>2} | {r["date"]} | {r["category"]:<10} | {r["amount"]:>6} | {r["payment_method"]:<6} | {r["description"]}')
    print()
    
#init_csv()
#list_expenses()

#Summaries (Monthly summary and category summary)
def monthly_summary():
    rows = read_expenses()
    totals = defaultdict(float)
    for r in rows:
        month = r["date"][:7]  # YYYY-MM
        totals[month] += float(r["amount"])
    print("\nMonth   | Total")
    print("-"*20)
    for m in sorted(totals.keys()):
        print(f"{m} | {totals[m]:.2f}")
    print()

def category_summary():
    rows = read_expenses()
    totals = defaultdict(float)
    for r in rows:
        cat = r["category"]
        totals[cat] += float(r["amount"])
    print("\nCategory     | Total")
    print("-"*20)
    for c in sorted(totals.keys()):
        print(f"{c:<12} | {totals[c]:.2f}")
    print()

#init_csv()
#monthly_summary()
#category_summary()

#Menu (Final step)
def menu():
    print("="*30)
    print(" Personal Expense Tracker ")
    print("="*30)
    print("1) Add Expense")
    print("2) List Expenses")
    print("3) Monthly Summary")
    print("4) Category Summary")
    print("5) Exit")

def main():
    init_csv()
    while True:
        menu()
        choice = input("Choose (1-5): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            list_expenses()
        elif choice == "3":
            monthly_summary()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("❌ Invalid choice.\n")

if __name__ == "__main__":
    main()



