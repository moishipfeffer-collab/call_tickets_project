from database.connection import db_action

def create_ticket(customer_name,titel,description,priority,status):
    query = """
    INSERT INTO call_tickets (customer_name,title,description,priority,status)
    VALUES (%s,%s,%s,%s,%s)
    """
    return db_action(query,(customer_name,titel,description,priority,status),fetch="lastrowid")

def read_tickets(ticket_id = None):
    if ticket_id is None:
        return db_action("SELECT * FROM call_tickets ORDER BY id",fetch="all")
    return db_action("SELECT * FROM call_tickets WHERE id = %s",(ticket_id,),fetch="one")

def update_ticket(ticket_id,status,old_status):
    query = "UPDATE call_tickets SET status = %s WHERE id = %s"
    return db_action(query,(status.upper(),ticket_id),old_status=old_status)

def delete_ticket(ticket_id):
    return db_action("DELETE FROM call_tickets WHERE id = %s",(ticket_id,))

def get_by_status_or_priority(search_by,values):
    if type(values) != list:
        query = f"SELECT * FROM call_tickets WHERE {search_by} = %s"
        values = (values,)
    else:
        set_fields = [f"{field} = %s" for field in search_by]
        query = f"SELECT * FROM call_tickets WHERE {set_fields[0]} and {set_fields[1]}"
    return db_action(query,values,fetch="all")

def read_status_ticket_history(ticket_id):
    query = "SELECT * FROM status_history WHERE ticket_id = %s ORDER BY id"
    return db_action(query,(ticket_id,),fetch="all")