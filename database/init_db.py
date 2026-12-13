from database.connection import db_action
import mysql.connector
def create_table():
    return db_action("""CREATE TABLE IF NOT EXISTS call_tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(25) NOT NULL,
    title VARCHAR(20) NOT NULL,
    description VARCHAR (55) NOT NULL,
    priority VARCHAR(8) NOT NULL,
    status VARCHAR(15) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);""")

create_table()
