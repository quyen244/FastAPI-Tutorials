from fastapi import FastAPI 
from pydantic import BaseModel 
# request body 



class Item(BaseModel):
    name : str
    description : str | None = None # optional field
    price : float
    tax : float | None = None # optional field


app = FastAPI()

# @app.post('/items/')
# async def create_item(item : Item):
#     item.name = item.name.capitalize() # capitalize the name of the item
#     item.name = item.name + str(item.price)
#     return item 

@app.post('/items/')
async def create_item(item : Item):
    item_dict = item.model_dump() # convert the item to a dictionary
    if item.tax:
        tax_with_price = item.price + item.tax
        item_dict.update({'tax_with_price' : tax_with_price}) # add the tax with price to the dictionary
    return item_dict 



@app.put('/items/{item_id}')
async def update_item(item_id : int , item : Item):
    return {'item_id' : item_id , **item.model_dump()}
