from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .schema import Note , User

app = FastAPI()

origins = [
    'http://localhost:8080',
    'http://localhost:3000',
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,   
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get('/')
async def root():
    return {"message": "Hello World"}

# Create 
@app.post('/notes/', response_model=Note)
async def create_note(note : Note):
    return note