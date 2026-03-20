import mysql.connector
from mysql.connector import Error
import os

db_config = {
    'host':     '127.0.0.1',
    'user':     'root',
    'password': '1234',
    'database': 'AiHdfcLoanApproval'
}

try:
    conn = mysql.connector.connect(**db_config)
    if conn.is_connected():
        print("Connected to MySQL successfully!")
        cursor = conn.cursor()
        cursor.execute("SELECT DATABASE()")
        print("Database:", cursor.fetchone()[0])
        conn.close()
    else:
        print("Connection failed!")
except Exception as e:
    print(f"Error connecting to MySQL: {e}")
