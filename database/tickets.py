from database.connection import db_action

ALLOWED_UPDATE_FIELDS = {"customer_name","title","description","priority","status"}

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

def update_ticket(product_id,fields:dict):
    if not fields:
        raise ValueError("no fields to update")
    invalid_fields = set(fields) - ALLOWED_UPDATE_FIELDS
    if invalid_fields:
        raise ValueError(f"ivalid fields: {invalid_fields}")
    set_clause = ",".join(f"{column} = %s" for column in fields)
    values = tuple(fields.values()) + (product_id,)
    query = f"UPDATE call_tickets SET {set_clause} WHERE id = %s"
    return db_action(query,values)

def delete_ticket(ticket_id):
    return db_action("DELETE FROM call_tickets WHERE id = %s",(ticket_id,))