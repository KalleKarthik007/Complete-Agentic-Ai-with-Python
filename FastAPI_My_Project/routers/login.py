# This login.py uses Json Web Token (JWT) to restrict the access to certain users and ensure who can access what.
# First create login.py file in routers

from fastapi import APIRouter, Depends, HTTPException,status
from Product import schemas, models

# To match the passwords from the DB with that of the entered password in docs, need to import databases(get_db), models, Depends, HTTPException for any errors
# and passlib (CryptContext), sqlalchemy.orm (Session)

from Product.databases import get_db
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from jose import JWTError, jwt

# To get the current user
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from Product.schemas import TokenData

SECRETKEY = "db7bf8d6b858cd6be340ae117f9bc2a6310dd4095caefa16c5df57072eee90ad"
ALGORITHM ='HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30

router = APIRouter()

# Since password is hashed in the DB, need to use password context

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
Oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_currentuser(token:str=Depends(Oauth2_scheme)):
    
    credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Could not validate the credentials", headers={"WWW-AUTHENTICATE":"BEARER"})
    
    try:
        payload = jwt.decode(token,SECRETKEY, algorithms=[ALGORITHM])
        username:str= payload.get('sub') # The payload.get('sub') contains the username
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    
# Once we have the get_currentuser function, we can make use of this to protect some of the routes, so that this user can access only those       
        


# First we need to install pip install "python-jose[cryptography]"
# In schemas.py we created the models, check once.
# The below is the utility function to generate the JWT, we created the data models first to define the structure of the data

def create_access_token(data:dict):
    to_encode = data.copy() # here we are making a copy of the data which is in dict format
    token_expiry_time = datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)    # here we calculate current time and make calculations as the token expiration is for 30 mins for that first import datetime and timedelta 
    to_encode.update({"exp":token_expiry_time}) # adding the expiration time to the data here
    encoded_jwt = jwt.encode(to_encode,SECRETKEY, algorithm=ALGORITHM) # here, we want to encode, pass the data that we want to encode
    return encoded_jwt

@router.post('/login')

def login(request:OAuth2PasswordRequestForm=Depends(), db: Session=Depends(get_db)): # let us create the request schema in schemas.py file and then import that here in this file
# Here we used Password request form imported from fastapi.security, because after developing code for current user to protect the routes,
# we do not have the provision to enter the credentials to authenticate, so we used password request form. and then install pip install python-multipart
#  db: Session=Depends(get_db) --> This is to access the database

    seller = db.query(models.Sellers).filter(models.Sellers.username == request.username).first()

    if not seller:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Invalid username: {request.username}')

    if not pwd_context.verify(request.password,seller.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid password")

    # Here we need to use the utility function that we created for generating the JWT, once the username and the password are correct then :

    access_token = create_access_token(data={'sub':seller.username})

    return {"access_token":access_token, "token_type":"bearer"}

# through this we can post the username and password into the docs, next step would be to compare the passwords that is in the DB with the one entered in docs
# to enable the login after verifying the credentials

# ****************************************************

# Once the user is logged in (username and password are verified in the DB with that of those values entered in docs),
#  next we need to create a JWT

