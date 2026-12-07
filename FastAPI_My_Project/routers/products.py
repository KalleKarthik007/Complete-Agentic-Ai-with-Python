
from fastapi import APIRouter, status, HTTPException
from Product import schemas, models
from sqlalchemy.orm import Session
from fastapi.params import Depends
from Product.databases import Base,engine,SessionLocal, get_db
from typing import List
from routers.login import get_currentuser


# Instead of using app instance here, we use APIRouter instance
# you get errors, need to import 

router = APIRouter(tags=['Products'])

# Now let us copy all the routes of Products from main.py file to here
# replace @app with @router

@router.post('/') # Instead of writing , tags=['Products'] in each and every route, we can add , tags=['Products'] in APIRouter(, tags=['Products'])

# and we can add Prefix in APIRouter(), instead of writing '/product' in every route

def addproduct(request:schemas.Product, db: Session=Depends(get_db)):
    #The DB should have the same model as we have created in the models.py like the id, price, description... for that first create the instance
    new_product = models.Product(name=request.name, description=request.description, price=request.price)
    db.add(new_product) # add the created object and add changes
    db.commit() # to finalize the changes and commit those changes into the DB
    db.refresh(new_product)

    return new_product

 # the below code is to fetch the data from the products table

@router.get('/',response_model=List[schemas.Showproduct])

def productinfo(db:Session=Depends(get_db),current_user:schemas.Sellers=Depends(get_currentuser)): # to protect the routes, you can add the user which we created in the login.py file and set the datatype of the user
    products = db.query(models.Product).all() 
    return products

# to get the product by their id

@router.get('/{id}', response_model=(schemas.Showproduct)) # we use ShowProduct model from the schemas.py file here. Here "List" is used by importing from typing module, because the db has list of products

def productid(id,db:Session=Depends(get_db)):
    product=db.query(models.Product).filter(models.Product.id==id).first()
    return product

@router.delete('/{id}')

def delete(id,db:Session=Depends(get_db)):
    db.query(models.Product).filter(models.Product.id==id).delete(synchronize_session=False)
    db.commit()
    return {f'The record is deleted with the {id}'}

@router.put('/{id}')
def putpro(id:int,request:schemas.Product, db:Session=Depends(get_db),):
    product_query= db.query(models.Product).filter(models.Product.id==id)

    if not product_query.first():
        raise HTTPException(status_code=404,detail='Product not found')
    
    
    product_query.update(request.model_dump())
    db.commit()
    return {f'The data is updated for the id: {id}'}
