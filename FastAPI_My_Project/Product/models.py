from Product.databases import Base
from sqlalchemy import Column,String, Integer, ForeignKey
from sqlalchemy.orm import relationship

class Product(Base):
    __tablename__="products"
    id=Column(Integer, primary_key=True, index=True)
    name=Column(String)
    description=Column(String)
    price = Column(Integer)
    
    #To establish a relationship between these two models Product and Sellers, we do that using a Foreign key
    sellers_id = Column(Integer, ForeignKey('Sellers.id'))

    #Alongwith this foreign key, need to link back all the products to the seller

    creator = relationship('Sellers',back_populates='products') # products here is the table name

    

class Sellers(Base):
    __tablename__="Sellers"
    id = Column(Integer, primary_key=True,index=True)
    username=Column(String)
    email=Column(String)
    password=Column(String)

    # Here in the Sellers model also, we need to establish the relationship with the products table as well

    products = relationship('Product', back_populates='creator') # here also we used products, which is used in creator, each of them back populates to each other
    