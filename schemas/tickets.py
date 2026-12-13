from pydantic import BaseModel,Field,field_validator
from typing import Literal

class TicketCreate(BaseModel):
    customer_name:str = Field(min_length=2)
    title:str = Field(min_length=10,max_length=50)
    description:str = Field(min_length=15,max_length=255)
    priority:Literal["HIGH","LOW","MEDIUM"]
    status:Literal["OPEN"]

    @field_validator("priority","status", mode='before')
    @classmethod
    def upper(cls, value:str):
        return value.upper()

class TicketUpdate(BaseModel):
    customer_name:str = Field(default = None,min_length=2)
    title:str = Field(default = None,min_length=10,max_length=50)
    description:str = Field(default = None,min_length=15,max_length=255)
    priority:Literal["HIGH","LOW","MEDIUM"] = Field(default=None)
    status:Literal["OPEN","CLOSED","IN_PROGRES"] = Field(default=None)


    @field_validator("priority","status", mode='before')
    @classmethod
    def upper(cls, value:str):
        return value.upper()
