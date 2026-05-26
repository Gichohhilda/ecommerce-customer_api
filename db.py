import mysql.connector

def get_connection():
   return mysql.connector.connect(
       host="localhost",
       user="userapi",
       password="Wanjiku2005.",
       database="ecommerce"
)

