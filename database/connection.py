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

def add_to_status_history(cursor,values:tuple):
    try:
        cursor.execute("""INSERT INTO status_history 
        (ticket_id,old_status,new_status)
        VALUES (%s,%s,%s)""",values)
    except mysql.connector.Error:
        raise
        

def db_action(query:str,params = None,fetch = None,old_status = None):
    connection = get_connection()
    cursor = None
    try:
        if fetch in ("all","one"):
            cursor = connection.cursor(dictionary=True)
        else:
            cursor = connection.cursor()
        if query.upper().strip().startswith("UPDATE"):
            add_to_status_history(cursor,(params[1],old_status,params[0]))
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