from fastapi import FastAPI #, HTTPException,status
from Product.databases import Base,engine,SessionLocal
# from Product import schemas
from Product import models
# from fastapi.params import Depends # Search for this in Google
# from sqlalchemy.orm import Session
# from typing import List
# #After installing/importing "bcrypt" and passlib
# from passlib.context import CryptContext
from routers import products, sellers,login

app=FastAPI(
    title='FastAPI Tutorial by AshutoshPawar',
    description="Karthik Learning",
    contact={
    "name": "Karthik",
    "url": "https://www.google.com",
    "email": "karthikkalle@gmail.com"
},
license_info={
    "name": "Apache 2.0",
    "url": "https://www.google.com"
},
#docs_url='/documentation'
) # Adding the meta data here 

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") 

models.Base.metadata.create_all(engine)
app.include_router(products.router)
app.include_router(sellers.router)
app.include_router(login.router)



# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.post('/productinfo', tags=['Products'])
# def addproduct(request:schemas.Product, db: Session=Depends(get_db)):
#     #The DB should have the same model as we have created in the models.py like the id, price, description... for that first create the instance
#     new_product = models.Product(name=request.name, description=request.description, price=request.price)
#     db.add(new_product) # add the created object and add changes
#     db.commit() # to finalize the changes and commit those changes into the DB
#     db.refresh(new_product)

#     return new_product

#  # the below code is to fetch the data from the products table

# @app.get('/products', tags=['Products'])

# def productinfo(db:Session=Depends(get_db)):
#     products = db.query(models.Product).all() 
#     return products

# # to get the product by their id

# @app.get('/product/{id}', response_model=List[(schemas.Showproduct)], tags=['Products']) # we use ShowProduct model from the schemas.py file here. Here "List" is used by importing from typing module, because the db has list of products

# def productid(id,db:Session=Depends(get_db)):
#     product=db.query(models.Product).filter(models.Product.id==id).first()
#     return product

# @app.delete('/product/{id}', tags=['Products'])

# def delete(id,db:Session=Depends(get_db)):
#     db.query(models.Product).filter(models.Product.id==id).delete(synchronize_session=False)
#     db.commit()
#     return {f'The record is deleted with the {id}'}

# @app.put('/product/{id}', tags=['Products'])
# def putpro(id:int,request:schemas.Product, db:Session=Depends(get_db),):
#     product_query= db.query(models.Product).filter(models.Product.id==id)

#     if not product_query.first():
#         raise HTTPException(status_code=404,detail='Product not found')
    
    
#     product_query.update(request.model_dump())
#     db.commit()
#     return {f'The data is updated for the id: {id}'}

# # Route for Sellers 

# #@app.post('/sellers') 

# #def sellers(request:schemas.Sellers):
#     return request

# # The above code returns 200 that is successful response, but to save it in the DB, we need to define a model (we gonna create Seller model)


# # The below code is to update the code in the DB ; db:Session.Depends(get_db) --> this is used to get the access to DB, we can use it like db.commit() or db.add()
# @app.post('/sellers', response_model=schemas.SellersResponse, tags=['Sellers']) 

# def create_sellers(request:schemas.Sellers,db:Session=Depends(get_db)):
#     hashedPassword = pwd_context.hash(request.password)
#     new_sellers = models.Sellers(username=request.username, email=request.email, password=hashedPassword) # here the password is not secured, to do that first need to do: pip install "bcrypt" and pip install passlib)
    
#     db.add(new_sellers)
#     db.commit()
#     db.refresh(new_sellers)
#     return new_sellers


# # API Router, this is very much essential because having 100s of routes in single file as the project grows becomes tougher to manage and creates confusion.
# # Having one file main.py does not make much sense.
# # We use router, to structure the application in a much more modular way such that we do not have a large chunk of code in one single file.
# # How do you create the router--> in our project folder (My_Project) create a folder "routers", create '__init__.py' file.
# # Here in this we only have two major routes, Products and Sellers