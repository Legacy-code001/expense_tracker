import streamlit as st
import requests
from datetime import datetime
import pandas as pd


API_URL = "http://localhost:8000"

def analytics_months_tab():
    if st.button("Analytics By Month"):
    
        response = requests.get(f"{API_URL}/expenses")
        data = response.json()


        breakdown = data.get("monthly_breakdown", [])

        data_months = {
            "Month": [row["month"] for row in breakdown],
            "Total": [row["total"] for row in breakdown],
            "Percentage": [row["percentage"] for row in breakdown],
        }
       
        st.title("Expense Breakdown by Months")

        

        df = pd.DataFrame(data_months)

        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.bar_chart(data=df_sorted.set_index("Month")["Percentage"], width=0, use_container_width=True)
        
        st.write(df)
