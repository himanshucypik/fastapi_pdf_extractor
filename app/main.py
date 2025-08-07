from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routes import pdf
#from frontend import *

app = FastAPI()
app.include_router(pdf.router)

templates = Jinja2Templates(directory="app/templates")
