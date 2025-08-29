from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get('/item/{item_id}')
def read_item(item_id:int,q:str=None):
    return {"item_id": item_id,'q':q}

class Item(BaseModel):
    name:str
    price:float
    password:str='dont show'

class itemResponse(BaseModel):
    name:str
    price:float

@app.post('/items/', response_model=itemResponse)
def create_item(item: Item):
    return item