from pydantic import BaseModel

# pydantic model for user registeration

class userRegister(BaseModel):
    username:str
    email:str
    password:str

# pydantic model for user Login

class loginUser(BaseModel):
    email:str
    password:str

# pydantic model for change_password

class change_password(BaseModel):
    email:str
    old_password:str
    new_password:str

# pydantic model for forget_password

class forget_password(BaseModel):
    email:str

# pydantic model for reset_password

class reset_password(BaseModel):
    email:str
    new_password:str
    


    