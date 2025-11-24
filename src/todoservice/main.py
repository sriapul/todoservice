import datetime
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.params import Depends
from sqlmodel import Session, select, update
from starlette.responses import RedirectResponse

from src.todoservice.db import init_db, get_session
from src.todoservice.models import Todo

logging.basicConfig(level=logging.DEBUG)

@asynccontextmanager
async def lifespan(app:FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan)

@app.get('/')
def root():
    return RedirectResponse('/ping')

@app.get('/ping')
def ping():
    return {"status" : "Running"}

# create todo, get todo and update todo
@app.post('/todo',response_model=Todo)
def create(todo:Todo,session:Session = Depends(get_session)):
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

@app.get('/todo/{todo_id}',response_model=Todo)
def get_todo(todo_id:int,session:Session = Depends(get_session)):
    query = select(Todo).where(Todo.id == todo_id) # ORM query
    result = session.exec(query).first()
    return result

@app.put('/todo',response_model=Todo)
def put_todo(todo:Todo, session:Session = Depends(get_session)):
    query = select(Todo).where(Todo.id==todo.id)
    todo_from_table = session.exec(query).first()
    todo_from_table.status = todo.status
    todo_from_table.updated_at = datetime.datetime.now(tz=datetime.timezone.utc)
    session.add(todo_from_table)
    session.commit()
    session.refresh(todo_from_table)
    return todo_from_table




