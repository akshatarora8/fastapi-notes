"""FastAPI Notes Application"""

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient

app = FastAPI()

# Mount static files (Bootstrap, CSS, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Jinja2 Templates directory
templates = Jinja2Templates(directory="templates")

# MongoDB connection
# 👉 Make sure this URI works in Compass as well
client = MongoClient("mongodb+srv://akshat123:akshat2002@clusternotes1.adttefb.mongodb.net")

# Database and Collection
db = client["notes"]          # database name
collection = db["notes"]         # collection name


# GET: Homepage with all notes
@app.get("/", response_class=HTMLResponse)
async def homepage(request: Request):
    docs = collection.find({})
    notes = [{"title": doc.get("title", ""), "desc": doc.get("desc", "")} for doc in docs]
    return templates.TemplateResponse("item.html", {"request": request, "notes": notes})


# POST: Add a note
@app.post("/", response_class=HTMLResponse)
async def add_note(title: str = Form(...), desc: str = Form(...)):
    collection.insert_one({"title": title, "desc": desc})
    return RedirectResponse("/", status_code=303)
