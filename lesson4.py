# middleware and CORS
import time
from fastapi import FastAPI , Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# allow front end to access the backend API from different origins (domains) using CORS (Cross-Origin Resource Sharing) middleware
origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8080",
    "http://sandeptrai.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# multi middleware examples


@app.get('/')
async def root():
    return {"message": "Hello World"}


@app.get('/items/{item_id}')
async def get_item(item_id : int):
    return {'item_id' : item_id}