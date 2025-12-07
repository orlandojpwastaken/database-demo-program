import mysql.connector
from config import HOST,USER,PASSWORD,DB

def get_connection():
    return mysql.connector.connect(host=HOST, user=USER, password=PASSWORD, database=DB)