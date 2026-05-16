import datetime

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.endpoints import endpoint


app = FastAPI()
app.mount(path="/static", app=StaticFiles(directory="static"), name="static")


@app.get('/helth')
def helthcheck():
    return JSONResponse({'status': 'ok', 'datetime': str(datetime.datetime.now())})


app.include_router(endpoint.router, prefix='')
