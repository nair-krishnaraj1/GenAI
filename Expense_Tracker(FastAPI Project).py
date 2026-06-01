from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

expensi = []
expense_counter = 1


class Expenses(BaseModel):
    expense_name: str
    expense_type: str
    expense_description: str
    expense_price: float
    expense_payment_type: str



@app.post("/AddExpense/")
async def add_exp(expenso: Expenses):

    global expense_counter

    new_expense = {
        "expense_id": expense_counter,
        "expense_name": expenso.expense_name,
        "expense_type": expenso.expense_type,
        "expense_description": expenso.expense_description,
        "expense_price": expenso.expense_price,
        "expense_payment_type": expenso.expense_payment_type
    }

    expensi.append(new_expense)

    expense_counter += 1

    return {
        "msg": "Expense added successfully",
        "data": expensi
    }



@app.get("/GetExpense/")
async def get_exp():

    return {
        "msg": "Expense retrieved successfully",
        "data": expensi
    }

@app.get("/getStudentsById/{expense_id}")
def get_expense_by_id(expense_id: int):
    for expi in expensi:
        if expi["enrollment"]==expense_id:
            return{
                "msg":"Student data retrieved successfully",
                "data":expensi
            }
    return{
        "msg":"student not found"
    }


@app.put("/PutExpenseByID/{expense_id}")
def put_exp_by_ID(expense_id: int, updated_no: Expenses):

    for expi in expensi:

        if expi["expense_id"] == expense_id:

            expi["expense_name"] = updated_no.expense_name
            expi["expense_type"] = updated_no.expense_type
            expi["expense_description"] = updated_no.expense_description
            expi["expense_price"] = updated_no.expense_price
            expi["expense_payment_type"] = updated_no.expense_payment_type

            return {
                "msg": "Data updated successfully",
                "data": expi
            }

    return {
        "msg": "Expense not found"
    }



@app.delete("/DeleteAll/")
def delete_all():

    expensi.clear()

    return {
        "msg": "All expenses deleted successfully"
    }