# Customer Management API

## Project Description
This project is a FastAPI CRUD application connected to MYSQL for managing customers

##Technologies used
-Python
-FastAPI
-MYSQL
-Uvicorn

#Features
-View customers 
-Add customers
-Update Customers
Delete customers

##API endpoints

### GET Customers
GET /customers


### POST Customer
POST /customers


### UPDATE Customer
PUT /customers/{customer_id}


### DELETE Customer
DELETE /customers/{customer_id}


## How to run the Project 

1. Activate the Virtual environment

bash
source venv/bin/activate

2. Run FastAPI server

bash 
uvicorn main:app --reload

3. Open docs page 
http://127.0.0.1:8000/docs

##AUTHOR
HILDA GICHOHI 
