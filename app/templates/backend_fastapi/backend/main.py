from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    id: int
    name: str

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/items')
def list_items():
    return [{'id':1, 'name':'Demo'}]