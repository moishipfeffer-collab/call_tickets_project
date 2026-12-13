from pydantic import BaseModel,Field,field_validator
from typing import Literal

class TicketCreate(BaseModel):
    customer_name:str = Field(min_length=2,max_length=100)
    title:str = Field(min_length=5,max_length=150)
    description:str 
    priority:Literal["HIGH","LOW","MEDIUM"]
    status:Literal["OPEN"]

    @field_validator("priority","status", mode='before')
    @classmethod
    def upper(cls, value:str):
        return value.upper()

