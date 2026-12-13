from fastapi import FastAPI,HTTPException,Request
from database.tickets import create_ticket,read_tickets,update_ticket,delete_ticket
from database.init_db import create_table
from schemas.tickets import TicketCreate,TicketUpdate
import mysql.connector

app = FastAPI()

@app.post("/tickets",status_code=201)
def add_ticket(ticket:TicketCreate):
    try:
        new_id = create_ticket(ticket.customer_name,ticket.title,ticket.description,ticket.priority,ticket.status)
        return {"message":"ticket added successfully","ticket_id":new_id}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    
@app.get("/tickets")
def get_all_tickets():
    try:
        tickets = read_tickets()
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    if not tickets:
        raise HTTPException(status_code=404,detail="no tickets!")
    return tickets

@app.get("/tickets/{ticket_id}")
def get_tickets(ticket_id:int):
    try:
        ticket = read_tickets(ticket_id)
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    if not ticket:
        raise HTTPException(status_code=404,detail="ticket not found")
    return ticket


@app.patch("/tickets/{ticket_id}")
def edit_ticket(ticket_id:int,ticket_data:TicketUpdate):
    fields = ticket_data.model_dump(exclude_unset=True)
    if not fields:
        raise HTTPException(status_code=400,detail="no fields to update!")
    if any(field is None for field in fields.values()):
        raise HTTPException(status_code=422,detail="cannot tnter a field with null")
    try:
        existing_ticket = read_tickets(ticket_id)
        if existing_ticket is None:
            raise HTTPException(status_code=404,detail="ticket not found")
        update_ticket(ticket_id,fields)
        return read_tickets(ticket_id)
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))


@app.delete("/tickets/{ticket_id}")
def remove_ticket(ticket_id:int):
    try:
        deleted_tickets = delete_ticket(ticket_id)
        if deleted_tickets == 0:
            raise HTTPException(status_code=404,detail="ticket not found")
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    return {"message":f"{deleted_tickets} ticket deleted"}