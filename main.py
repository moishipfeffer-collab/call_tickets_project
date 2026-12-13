from fastapi import FastAPI,HTTPException,Request
from database.tickets import create_ticket,read_tickets,update_ticket,delete_ticket,get_by_status_or_priority,read_status_ticket_history
from database.init_db import create_table,create_history
from schemas.tickets import TicketCreate
import mysql.connector

app = FastAPI()

@app.middleware("http")
async def request_info(request:Request,call_next):
    response = await call_next(request)
    print(f"{request.method} {request.url.path} -> {response.status_code}")
    return response

@app.post("/tickets",status_code=201)
def add_ticket(ticket:TicketCreate):
    try:
        new_id = create_ticket(ticket.customer_name,ticket.title,ticket.description,ticket.priority,ticket.status)
        return {"message":"ticket added successfully","ticket_id":new_id}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    
@app.get("/tickets")
def get_tickets(priority:str = None,status:str = None, priority_value = None,status_value = None):
    if priority != "priority" and priority is not None or status != "status" and status is not None:
        raise HTTPException(status_code=422,detail="can search just by priority or status")
    try:
        if priority is None and status is None:
            tickets = read_tickets()
            if not tickets:
                raise HTTPException(status_code=404,detail="no tickets!")
        else:
            if priority is None or status is None:
                tickets = get_by_status_or_priority(priority or status,(priority_value,) or (status_value,))
            else:
                tickets = get_by_status_or_priority(["priority","status"],(priority_value,status_value))
        return tickets
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))

@app.get("/tickets/{ticket_id}")
def get_tickets(ticket_id:int):
    try:
        ticket = read_tickets(ticket_id)
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    if not ticket:
        raise HTTPException(status_code=404,detail="ticket not found")
    return ticket

@app.patch("/tickets/{ticket_id}/status")
def edit_ticket(ticket_id:int,status):
    statuses = ["OPEN","IN_PROGRESS","CLOSED"]
    ticket = read_tickets(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404,detail="ticket not found")
    try:
        valid = False
        for i in range(len(statuses) - 1):
            if statuses[i] == ticket["status"] and status.upper() == statuses[i+1]:
                valid = True
            if ticket["status"] == "OPEN" and status.upper() == "CLOSED":
                valid = True
        if valid is False:
            raise HTTPException(status_code=409,detail="not valid status changing")
        updated = update_ticket(ticket_id,status,ticket["status"])
        return {"message":f"{updated} ticket updated successfully"}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))


@app.delete("/tickets/{ticket_id}",status_code=204)
def remove_ticket(ticket_id:int):
    ticket = read_tickets(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404,detail="ticket not found")
    if ticket["status"] == "CLOSED":
        raise HTTPException(status_code=409,detail="can not remove when status is closed")
    try:
        deleted_tickets = delete_ticket(ticket_id)
        return {"message":f"{deleted_tickets} ticket deleted"}
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))
        

@app.get("/tickets/{ticket_id}/history")
def get_ticket_status_history(ticket_id:int):
    ticket = read_tickets(ticket_id)
    if ticket is None:
        raise HTTPException(status_code=404,detail="ticket not found")
    try:
        ticket_history = read_status_ticket_history(ticket_id)
        return ticket_history
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500,detail=str(e))