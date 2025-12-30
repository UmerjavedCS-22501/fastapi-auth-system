from fastapi import FastAPI
from schema import userRegister,loginUser,reset_password,change_password,forget_password
from Auth import hash_password,verify_password
import json
import os


# load data function

def load_data():
    filename="user.json"
    if not os.path.exists(filename):
        with open (filename,'w') as f:
            json.dump([],f)
        return []
    else:
        with open(filename,'r') as f:
            data= json.load(f)
            return data
        
# add data  in json file 
    
def add_data(new_data):
    data=load_data()
    for record in data:
        if record['email']==new_data.email:
            return False
    if len(data)==0:
        user_id=1
    else:
        user_id=len(data)+1
    data.append({
        'user_id':user_id,
        'username':new_data.username,
        'email':new_data.email,
        'password':str(hash_password(new_data.password))
    })
    with open('user.json','w') as f:
        json.dump(data,f)
    return True

def update_passwowrd(email:str,new_password:str):
    data=load_data()
    for user in data:
        if user['email']==email:
            user['password']=str(hash_password(new_password))
            with open ('user.json','w') as f:
                json.dump(data,f)
                return True
    return False

app=FastAPI()

# get
@app.get('/')
def home ():
    return{
        'message':'Server in runing you are online'
    }

# Register user

@app.post('/Register')
def create_user(user:userRegister):
    username=user.username
    email=user.email
    password=(user.password)
    is_sucess=add_data(new_data=user)
    if is_sucess:
        return{
            'user':user.model_dump()
        }
    else:
        return{
            'message':'user already exist'
        }

# Login user
@app.post('/login')
def login_user(user_data:loginUser):
    email=user_data.email
    password=user_data.password
    data=load_data()
    for record in data:
        if record['email']==user_data.email:

            if verify_password(user_data.password, record['password']):
                return {"message": "login successful"}

        
            return ('invalid credentials')
    return{
        'message':'user not found'
    }


@app.post('/change Password')
def change_password(user:change_password):
    data=load_data()
    for record in data:
        if record['email']==user.email:

            if verify_password(user.old_password, record['password']):
                update_passwowrd(user.email,user.new_password)
                return{
                    'message':'password change sucessfully'
                }
            return{
                'message':'old password in incorect'
            }
    return{
        'message':'user not found'

    }

@app.post('/forget_password')
def forget_password(user:forget_password):
    data=load_data()
    for record in data:
        if record['email']==user.email:
            return{
                'message':'email verified process to reset password'
            }
        
    return{
        'message':'email not found'
    }

@app.post('/reset_password')
def reset_password(user:reset_password):
    is_update=update_passwowrd(
        email=user.email,
        new_password=user.new_password
    )
    if is_update:
        return{
            'message':'password reset sucessfull'
        }
    return{
        'message':'user not found'
    }






