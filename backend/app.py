import streamlit as st

import pandas as pd
df = pd.DataFrame({
    "date":["23-06-02,", "23-06-02", "23-06-03"],
    "Amount": [23, 48, 97]
    })

st.table(df)
st.title("Financial Management System")

expense_dt = st.date_input("Expense Date: ")

if expense_dt:
    st.write(f"Exopense date is: {expense_dt}")

#Header
st.header(F"THE IS THE FIRST LEVEL HEADER")
subheader = st.subheader(f"and the subheader")
st.text(f"the text")

#display
st.subheader(f"the subheader")
st.write(f"the notes")
st.table({"Column 1": [1,2,3], "Column 2": [4,5,6] })

#chart
st.subheader("for chart")
st.line_chart([1,2,3,4,5])

#slider
st.subheader("for slider")
value = st.slider("slelect a value, 1,  10")
st.write(f"the value is {value}")

#checkbox
if st.checkbox("show/hide"):
    st.write("Box checked")

#select box
selected = st.selectbox("select a box", [1,2,3], label_visibility='collapsed')
st.write(f"the selected box: {selected}")

#multiselect
multiple_selection = st.multiselect("select multiple option:",  [1, 2, 3, 4, 5])
st.write(f"the selected are: {multiple_selection}")