from pydantic import BaseModel, ConfigDict
from typing import Optional

class Product(BaseModel):
    name:str
    description:str
    price:int

# The below class is created to ensure the response of the API (what to show and what not to show while fetching that request)

class Showproduct(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    name:str
    price:int # whatever we need we can give only those parameters, now only name and price will be displayed.

class Sellers(BaseModel):
    username:str
    email:str
    password:str

class SellersResponse(BaseModel):
    model_config= ConfigDict(from_attributes=True)
    username:str
    email:str

class loginschema(BaseModel):
    username:str
    password:str


class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    Username:Optional[str]=None