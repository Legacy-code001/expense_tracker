import streamlit as st
import requests
from datetime import datetime
import pandas as pd


API_URL = "http://localhost:8000"

def analytics_by_months_tab():
    if st.button("Analytics By Month"):
    
        response = requests.get(f"{API_URL}/expenses")
        data = response.json()

        for i in range(len(data)):
                expense_date = data[i]["expense-date"]
                amount = data[i]["amount"]
                category = data[i]["category"]
                notes = data[i]["notes"]
        
        # month = [(datetime.strptime(expense_day, "%Y-%m-%d")).strftime(%B) for expense_day in expense_date]

        data = {
            "month": [(datetime.strptime(expense_day, "%Y-%m-%d")).strftime(%B) for expense_day in expense_date]
            a  
        }
        
        data =  {
                "Category": list(data.keys()),
                "Total": [data[category]["total"] for category in data ],
                "Percentage": [data[category]["percentage"] for category in data ]
            }

        df = pd.DataFrame(data)
