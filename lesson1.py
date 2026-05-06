from fastapi import FastAPI

app = FastAPI()

@app.get("/") # get : opperation or method , '/' : path or api endpoint 
async def root(): # function
    return {"message": "This is a lesson 1 FastAPI application!"}

@app.get("/items/{item_id}")
async def read_item(item_id : int): # declare the type of a path parameter 
    return {'item_id' : item_id}

# The value of the path parameter item_id will be passed to your function as the argument item_id.

# {
#   "detail": [
#     {
#       "type": "int_parsing",
#       "loc": [
#         "path",
#         "item_id"
#       ],
#       "msg": "Input should be a valid integer, unable to parse string as an integer",
#       "input": "foo"
#     }
#   ]
# }

# Order matters 
@app.get("/users/me")
async def read_user_me():
    return {"user_id": "the current user"}


@app.get("/users/{user_id}")
async def read_user(user_id: str):
    return {"user_id": user_id}

# 




from enum import Enum

class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"

class Choices(int, Enum):
    alexnet = 1
    resnet = 2
    lenet = 3



@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet: # model_name is ModelName.alexnet would also work
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet": # model_name is ModelName.value would also work
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}


@app.get('/choices/{choice}')
async def get_choice(choice: Choices):
    return {"choice": choice}   