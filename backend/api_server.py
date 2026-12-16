from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
from typing import List
from db_handler import fetch_expenses
from db_handler import insert_expense
from db_handler import delete_expenses_for_date



app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str


@app.get("/expenses/{expense_date}", response_model=List[Expense])
def expense_details(expense_date: date):
    expenses = fetch_expenses(expense_date)
    return expenses

@app.post("/expenses/{expense_date}")
def update_expense(expense_date: date, expenses: List[Expense]):
    delete_expenses_for_date(expense_date)
    for expense in expenses:
        insert_expense(expense_date, expense.amount, expense.category, expense.notes)
    return {"message": "expenses updated successfully"}

