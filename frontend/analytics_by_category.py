import streamlit as st
import requests
from datetime import datetime
import pandas as pd


API_URL = "http://localhost:8000"

def analytics_category_tab():
    col1, col2 = st.columns(2)
    with col1:
       start_date = st.date_input("Start Date", datetime(2024,8,2))
    with col2:
        end_date = st.date_input("End Date", datetime(2024,8,2))
    
    if st.button("Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }
    
        response = requests.post(f"{API_URL}/analytics", json=payload)
        data = response.json()


        data =  {
                "Category": list(data.keys()),
                "Total": [data[category]["total"] for category in data ],
                "Percentage": [data[category]["percentage"] for category in data ]
            }
        df = pd.DataFrame(data)

        df_sorted = df.sort_values(by="Percentage", ascending=False)
        

        st.title("Expense Breakdown by category")

        st.bar_chart(data=df_sorted.set_index("Category")["Percentage"], width=0, use_container_width=True)

        df_sorted['Total'] = df_sorted['Total'].map("{:.2f}".format)
        df_sorted['Percentage'] = df_sorted['Percentage'].map("{:.2f}".format)
        st.table(df_sorted)
        # st.write(data)
