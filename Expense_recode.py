# ============================
#      EXPENSE TRACKER
# ============================

expenses = []

def add_expense():
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))

    expenses.append([category, amount])

    print("✅ Expense Added Successfully!\n")


def view_expenses():
    if len(expenses) == 0:
        print("No Expenses Found!\n")
        return

    print("\n----------- Expense List -----------")
    print("No.\tCategory\tAmount")

    for i in range(len(expenses)):
        print(i + 1, "\t", expenses[i][0], "\t\t₹", expenses[i][1])

    print()


def total_expense():
    total = 0

    for item in expenses:
        total = total + item[1]

    print("💰 Total Expense = ₹", total)
    print()


def delete_expense():
    if len(expenses) == 0:
        print("No Expenses to Delete!\n")
        return

    view_expenses()

    num = int(input("Enter Expense Number to Delete: "))

    if num >= 1 and num <= len(expenses):
        removed = expenses.pop(num - 1)
        print("🗑 Deleted:", removed[0], "₹", removed[1])
    else:
        print("Invalid Number!")

    print()


def search_category():
    if len(expenses) == 0:
        print("No Expenses Found!\n")
        return

    search = input("Enter Category to Search: ")

    found = False

    print("\nMatching Expenses")

    for item in expenses:
        if item[0].lower() == search.lower():
            print(item[0], "₹", item[1])
            found = True

    if found == False:
        print("No Expense Found!")

    print()


def highest_expense():
    if len(expenses) == 0:
        print("No Expenses Found!\n")
        return

    highest = expenses[0]

    for item in expenses:
        if item[1] > highest[1]:
            highest = item

    print("Highest Expense")
    print(highest[0], "₹", highest[1])
    print()


def lowest_expense():
    if len(expenses) == 0:
        print("No Expenses Found!\n")
        return

    lowest = expenses[0]

    for item in expenses:
        if item[1] < lowest[1]:
            lowest = item

    print("Lowest Expense")
    print(lowest[0], "₹", lowest[1])
    print()


# ============================
# Main Menu
# ============================

while True:

    print("================================")
    print("       EXPENSE TRACKER")
    print("================================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Search by Category")
    print("6. Highest Expense")
    print("7. Lowest Expense")
    print("8. Exit")
    print("================================")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        search_category()

    elif choice == "6":
        highest_expense()

    elif choice == "7":
        lowest_expense()

    elif choice == "8":
        print("\nThank You for Using Expense Tracker ❤️")
        break

    else:
        print("Invalid Choice!\n")
        