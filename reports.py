from storage import load_expenses
def total_expenses():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found!")
        return
    total=0
    for expense in expenses:
        total+= expense["amount"]
    print("\n===========TOTAL EXPENSES ==========")
    print("Total Amount Spent: Rs.", total) 

def category_summary():
    expenses = load_expenses()
    if not expenses:
        print("No expenses found!")
        return
    summary = {}
    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]
        if category in summary:
            summary[category]+=amount
        else:
            summary[category]=amount
    print("\n========== CATEGORY SUMMARY=======")
    for category, total in summary.items(): 
        print(category, ":", "Rs.",total)              