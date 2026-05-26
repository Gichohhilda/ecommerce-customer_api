from fastapi import FastAPI
from pydantic import BaseModel
from db import get_connection

app = FastAPI()

class Customer(BaseModel):
   name: str
   email: str

@app.get("/customers")
def get_customers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM customers")
    result = cursor.fetchall()

    conn.close()
    return result

@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM customers WHERE ID=%s", (customer_id,))
    result = cursor.fetchone()

    conn.close()
    return result

@app.post("/customers")
def create_customer(customer: Customer):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
          "INSERT INTO customers (name, email) VALUES (%s, %s)",
           (customer.name, customer.email)
)

    conn.commit()
    conn.close()

    return {"message": "Customer created successfully"}

@app.put("/customers/{customer_id}")
def update_customer(customer_id: int, customer: Customer):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
    "UPDATE customers SET name=%s, email=%s,  WHERE id=%s",
     (customer.name, customer.email, customer_id)
)

    conn.commit()
    conn.close()

    return {"message": "Customer updated successfully"}

@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int, customer: Customer):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM customers WHERE id=%s",
    (customer_id)
)

    conn.commit()
    conn.close()

    return {"message": "Customer deleted successfully"}
