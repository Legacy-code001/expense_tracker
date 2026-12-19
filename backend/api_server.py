from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date, datetime
from typing import List
from db_handler import fetch_expenses
from db_handler import insert_expense
from db_handler import delete_expenses_for_date
from db_handler import fetch_expenses_range
from db_handler import fetch_all_records



app = FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class Analytics(BaseModel):
    start_date: date
    end_date: date

class Analytics_months(BaseModel):
    expense_date: date
    amount: float
    category: str
    notes: str


# from datetime import date, datetime
# from fastapi import HTTPException


def _parse_month_name(expense_date) -> str:
    if isinstance(expense_date, (date, datetime)):
        return expense_date.strftime("%B")
    return date.fromisoformat(str(expense_date)).strftime("%B")

@app.get("/expenses")
def expense_all_details():
    expenses = fetch_all_records()

    if expenses is None:
        raise HTTPException(
            status_code=500,
            detail="Failed to retrieve expense summary from the database.",
        )

    get_total = sum(row["amount"] for row in expenses)

    monthly_totals: dict[str, float] = {}
    for item in expenses:
        month_name = _parse_month_name(item["expense_date"])
        monthly_totals[month_name] = (monthly_totals.get(month_name, 0.0) + item["amount"])
        

    monthly_breakdown = [

        {
            "month": month, 
            "total": total, 
            "percentage": round((total/get_total) * 100, 2) if get_total > 0 else 0
        }
        for month, total in monthly_totals.items() 
    ]
    return {
        "monthly_breakdown": monthly_breakdown, 
    }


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

@app.post("/analytics/")
def analyse_range_expenses(the_range: Analytics):
    the_range_expense = fetch_expenses_range(the_range.start_date, the_range.end_date)

    if the_range_expense is None:
        return HTTPExeptionn(status_code=500, details="Failed to retrieve expense summary from the database.")
    # return the_range_expense

    get_total = sum([total["total"] for total in the_range_expense])

    category_percentage = {}
    for groups in the_range_expense:
        percentage = (groups["total"]/get_total) * 100 if get_total != 0 else 0

        category_percentage[groups["category"]] = {
            "total": groups["total"],
            "percentage": percentage
        }
    return category_percentage

