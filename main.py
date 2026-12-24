from expense_manager import add_expense,view_expenses,search_expenses,delete_expense
from reports import total_expenses,category_summary

while True:

    print("\n===== EXPENSE TRACKER =====")

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expense")
    print("4. Delete Expense")
    print("5. Total Expenses")
    print("6. Category Summary")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()
    elif choice == "3":
        search_expenses()
    elif choice == "4":
        delete_expense()
    elif choice == "5":
        total_expenses()
    elif choice == "6":
        category_summary()

    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")
