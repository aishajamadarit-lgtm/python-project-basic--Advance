import mysql.connector
from mysql.connector import Error


def get_connection():
    """Establishes and returns a MySQL connection."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',         # Replace with your MySQL username
            password='',  # Replace with your MySQL password
            database='cafe_db'   # Ensure this database exists
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None
