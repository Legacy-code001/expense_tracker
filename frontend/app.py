import streamlit as st
import requests
from datetime import datetime


API_URL = "http://localhost:8000"

st.title("Financial Management System")
tab1, tab2 = st.tabs(["Add/Update", "Analytics"])

with tab1:
    expense_date = st.date_input("Expense Date", datetime(2024,8,9), label_visibility="collapsed")
    response = requests.get(f"{API_URL}/expenses/{expense_date}")
    if response.status_code == 200:
        expenses_details = response.json()
        st.write(expenses_details)
    else:
        st.error("failed to retrieve expenses")
        expenses_details = []
    categories = ["Rent", "Food", "Shopping", "Entertainment", "Others"]

    with st.form(key="expense_form"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.subheader("Amount")
        with col2:
            st.subheader("category")
        with col3:
            st.subheader("notes")
        expenses_supplied = []
        for i in range(5):
            if i < len(expenses_details):
                amount = expenses_details[i]["amount"]
                category = expenses_details[i]["category"]
                notes = expenses_details[i]["notes"]
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(label="Amount", min_value=0.0,  step=1.0, value=amount , key=f"amount_{i}", label_visibility="collapsed")
            with col2:
                category_input = st.selectbox(label="category", options=categories, index=categories.index(category), key=f"category_{i}", label_visibility="collapsed")
            with col3:
                notes_input = notes_input = st.text_input(label="notes", value=notes, key=f"notes_{i}", label_visibility="collapsed" )
            expenses_supplied.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })
        submit_button = st.form_submit_button()
        if submit_button:
            expense_filtered = [expense for expense in expenses_supplied if expense["amount"] > 0]

            response = requests.post(f"{API_URL}/expenses/{expense_date}", json=expense_filtered)
            if response.status_code == 200:
                st.success("expenses updated succesfully")
            else:
                st.error(f"Failed to update expenses.{response.text}")