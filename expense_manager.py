from storage import load_expenses, save_expenses
from datetime import date


def add_expense():

    expenses = load_expenses()

    expense_id = max(
        [expense["id"] for expense in expenses],
        default=0


    ) + 1

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    expense = {
        "id": expense_id,
        "date": str(date.today()),
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found!")
        return
    print("\n========= EXPENSE HISTORY ========")
    for expense in expenses:
        print("-----------------------------------")
        print("ID          :",expense["id"])
        print("Date        :", expense["date"])
        print("Category     :",expense["category"])
        print("Description  :",expense["description"])
        print("Amount       :",expense["amount"])
    print("-------------------------------------") 

def search_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found!")
    search_category = input("enter category to search: ")
    found = False
    for expense in expenses:
     if expense["category"].lower() == search_category.lower():
        print("\nExpense Found!")
        print("----------------------------")
        print("ID            :",expense["id"])
        print("Date          :",expense["date"])
        print("Category      :", expense["category"])
        print("Description   :",expense["description"])
        print("Amount        : Rs.",expense["amount"])
        found = True
    if not found:
     print("NO expenses found in this category.")  

def delete_expense():
   expenses = load_expenses()
   if not expenses:
      print("No expenses found!")
      return
   expense_id = input("enter expense ID to delete: ")
   found = False
   for expense in expenses:
      if str(expense["id"]) == expense_id:
         expenses.remove(expense)
         save_expenses(expenses)
         print("Expense deleted successfully!")
         found = True
         break
   if not found:
      print("Expense ID not found!")  

                  