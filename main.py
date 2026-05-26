from fastapi import FastAPI
from pydantic import BaseModel
from db import get_connection


app = FastAPI()


class Customer(BaseModel):
    full_name: str
    email: str


@app.get("/")
def home():
    return {"message": "FastAPI works"}


@app.get("/customers")
def get_customers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)


    cursor.execute("SELECT * FROM customers")
    result = cursor.fetchall()


    conn.close()
    return result


@app.post("/customers")
def add_customer(customer: Customer):
    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("INSERT INTO customers (full_name, email) VALUES (%s, %s)",
                  (customer.full_name, customer.email)
    )


    conn.commit()
    conn.close()


    return {"message": "Customer added"}


@app.put("/customers/{customer_id}")
def update_customer(customer_id: int, customer: Customer):
    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("UPDATE customers SET full_name=%s, email=%s WHERE customer_id=%s",
                  (customer.full_name, customer.email, customer_id)
    )


    conn.commit()
    conn.close()


    return {"message": "Customer update"}


@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):
    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("DELETE FROM customers WHERE customer_id=%s",(customer_id,)
    )


    conn.commit()
    conn.close()


    return {"message": "Customer deleted"}

