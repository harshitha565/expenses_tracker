import streamlit as st
from datetime import date
from storage import load_expenses, save_expenses

st.set_page_config(page_title="Expenses Tracker", page_icon="💰")
st.title("💰 Expenses Tracker")

expenses = load_expenses()

st.header("Add New Expense")
with st.form("add_form"):
    category = st.selectbox("Category", ["Food", "Travel", "Shopping", "Bills", "Health", "Other"])
    description = st.text_input("Description")
    amount = st.number_input("Amount", min_value=1.0, step=10.0)
    submitted = st.form_submit_button("Add Expense")

    if submitted:
        new_id = max([e["id"] for e in expenses], default=0) + 1
        expense = {
            "id": new_id,
            "date": str(date.today()),
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        save_expenses(expenses)
        st.success("Expense added successfully!")
        st.rerun()

total = sum(e["amount"] for e in expenses)
st.metric("Total Spent", f"Rs. {total}")

st.header("Category-wise Report")
if expenses:
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    st.bar_chart(totals)
else:
    st.info("No expenses found!")

st.header("All Expenses")
st.dataframe(expenses)