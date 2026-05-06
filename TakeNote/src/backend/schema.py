from pydantic import BaseModel


class User(BaseModel):
    username : str 
    password : str 

class Note(BaseModel):
    user_id : int 
    content : str 
    