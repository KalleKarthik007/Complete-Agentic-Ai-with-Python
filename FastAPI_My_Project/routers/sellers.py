from fastapi import APIRouter, status, HTTPException
from Product import schemas, models
from sqlalchemy.orm import Session
from fastapi.params import Depends
from Product.databases import Base,engine,SessionLocal, get_db
from typing import List
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") 

router = APIRouter(tags=['Sellers'])

@router.post('/sellers', response_model=schemas.SellersResponse) 

def create_sellers(request:schemas.Sellers,db:Session=Depends(get_db)):
    hashedPassword = pwd_context.hash(request.password)
    new_sellers = models.Sellers(username=request.username, email=request.email, password=hashedPassword) # here the password is not secured, to do that first need to do: pip install "bcrypt" and pip install passlib)
    
    db.add(new_sellers)
    db.commit()
    db.refresh(new_sellers)
    return new_sellers

