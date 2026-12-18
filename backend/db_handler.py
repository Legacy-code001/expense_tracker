import mysql.connector
from contextlib import contextmanager
from server_log import log_config

logger = log_config("db_handler")

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="@LEGolamide001",
        database="expense_manager"
    ) 

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    print("Closing cursor")
    cursor.close()
    connection.close()


def fetch_all_records():
    query = "SELECT * from expenses"

    with get_db_cursor() as cursor:
        cursor.execute(query)
        expenses = cursor.fetchall()
        return expenses
        # for expense in expenses:
            # print(expense)


def fetch_expenses(expense_date):
    logger.info(f"fetch expense for date called with {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        return expenses
def fetch_expenses_range(start_date, end_date):
    with get_db_cursor() as cursor:
        cursor.execute('''SELECT category, SUM(amount) as total
        FROM expenses WHERE expense_date BETWEEN %s and %s 
        GROUP BY category''', (start_date, end_date,)
        )
        expenses = cursor.fetchall()
        return expenses


def insert_expense(expense_date, amount, category, notes):
    logger.info(f"insert expense for date called with: {expense_date}, amount: {amount}, category: {category}, notes: {notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )


def delete_expenses_for_date(expense_date):
    logger.info(f"delete expense for date called with {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))


if __name__ == "__main__":
    # fetch_all_records()
    # fetch_expenses_for_date("2024-08-01")
    # insert_expense("2024-08-20", 300, "Food", "Panipuri")
    # delete_expenses_for_date("2024-08-20")
    # fetch_expenses_for_date("2024-08-01")
    details = fetch_expenses("2024-08-02")
    for val in details:
        print(val)