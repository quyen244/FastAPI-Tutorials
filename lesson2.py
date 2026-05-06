from fastapi import FastAPI

# query parameters 

app = FastAPI()

fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10): # paremeter : data type = default value 
    return fake_items_db[skip : skip + limit]


# optional query parameters 
@app.get('/users/{user_id}/items/{item_id}')
async def read_item(user_id: str, item_id: str, q: str | None = None, short : bool = False): # query parameter : data type | None = default value 
    item = {"item_id": item_id, "user_id": user_id}
    if q:
        item.update({"q": q})
    if not short:
        item.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item


@app.get('/items/{item_id}')
async def read_user_item(item_id: str, needy: str):
    item = {"item_id": item_id, "needy": needy}
    return item