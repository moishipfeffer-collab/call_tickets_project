import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host = "localhost",
        port = 3306,
        user = "root",
        password = "kodkod",
        database = "tickets",
        use_pure = True
    )

def db_action(query,params = None,fetch = None):
    connection = get_connection()
    cursor = None
    try:
        if fetch in ("all","one"):
            cursor = connection.cursor(dictionary=True)
        else:
            cursor = connection.cursor()
        cursor.execute(query,params or ())
        if fetch == "all":
            return cursor.fetchall()
        if fetch == "one":
            return cursor.fetchone()
        connection.commit()
        if fetch == "lastrowid":
            return cursor.lastrowid
        return cursor.rowcount
    except mysql.connector.Error:
        connection.rollback()
        raise 
    finally:
        if cursor is not None:
            cursor.close()
        connection.close()