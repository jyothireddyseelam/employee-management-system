from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Employee(BaseModel):
    id: int
    name: str
    department: str
    salary: int


employees = [
    {
        "id": 1,
        "name": "Jyothi",
        "department": "IT",
        "salary": 5000
    }
]


@app.get("/")
def home():
    return {"message": "Employee Management System"}


@app.get("/employees")
def get_employees():
    return employees


@app.post("/employees")
def add_employee(employee: Employee):

    employees.append(employee.dict())

    return {
        "message": "Employee added successfully"
    }

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return {"message": "Employee not found"}

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            employees.remove(employee)

            return {
                "message": "Employee deleted successfully"
            }

    return {
        "message": "Employee not found"
    }