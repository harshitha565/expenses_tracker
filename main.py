import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Expense Tracker", page_icon="💰")
st.title("💰 Expense Tracker")

FILE = "expenses.csv"

# File lekapothe create cheyi
if not os.path.exists(FILE):
    pd.DataFrame(columns=["Date", "Category", "Description", "Amount"]).to_csv(FILE, index=False)

def load_data():
    return pd.read_csv(FILE)

def save_data(df):
    df.to_csv(FILE, index=False)

menu = st.sidebar.selectbox("Menu", ["Add Expense", "View Expenses", "Search Expense", "Delete Expense", "Total Expenses", "Category Summary"])

df = load_data()

if menu == "Add Expense":
    st.header("➕ Add Expense")
    date = st.date_input("Date")
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Entertainment", "Health", "Bills", "Other"])
    desc = st.text_input("Description")
    amount = st.number_input("Amount", min_value=0.0, step=10.0)
    if st.button("Add"):
        if desc == "":
            st.warning("Description ivvu!")
        else:
            new_row = pd.DataFrame([{"Date": date, "Category": category, "Description": desc, "Amount": amount}])
            df = pd.concat([df, new_row], ignore_index=True)
            save_data(df)
            st.success("Expense added!")

elif menu == "View Expenses":
    st.header("📋 View Expenses")
    st.dataframe(df, use_container_width=True)

elif menu == "Search Expense":
    st.header("🔍 Search Expense")
    q = st.text_input("Search by description / category")
    if q:
        result = df[df["Description"].str.contains(q, case=False, na=False) | df["Category"].str.contains(q, case=False, na=False)]
        st.dataframe(result, use_container_width=True)

elif menu == "Delete Expense":
    st.header("🗑️ Delete Expense")
    st.dataframe(df, use_container_width=True)
    if len(df) > 0:
        idx = st.number_input("Delete cheyalsina row number (0 nundi start)", min_value=0, max_value=len(df)-1, step=1)
        if st.button("Delete"):
            df = df.drop(index=idx).reset_index(drop=True)
            save_data(df)
            st.success("Deleted!")
            st.rerun()

elif menu == "Total Expenses":
    st.header("💵 Total Expenses")
    total = df["Amount"].sum() if len(df) > 0 else 0
    st.metric("Total", f"₹ {total}")

elif menu == "Category Summary":
    st.header("📊 Category Summary")
    if len(df) > 0:
        summary = df.groupby("Category")["Amount"].sum()
        st.bar_chart(summary)
        st.dataframe(summary)
    else:
        st.info("Inka expenses levu")
