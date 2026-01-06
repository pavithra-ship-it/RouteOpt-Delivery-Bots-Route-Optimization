from fastapi import FastAPI
from .api import router
from .db import engine
from .models import Base

Base.metadata.create_all(bind=engine)
app = FastAPI(title='RouteOpt')
app.include_router(router, prefix='/api')

@app.get('/')
def root():
    return {'message':'RouteOpt running'}