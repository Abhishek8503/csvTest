import os
from fastapi import FastAPI, Request, Form, Header
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from supabase import create_client, Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)
templates = Jinja2Templates(directory="templates")

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_table(request: Request):
    response = supabase.table("items").select("*").order("id").execute()
    items = response.data
    return templates.TemplateResponse("index.html", {"request": request, "items": items})

@app.get("/items")
async def get_items(authorization: str = Header(...)):
    supabase.auth.set_access_token(authorization)
    response = supabase.table("items").select("*").execute()
    return response.data

@app.post("/add", response_class=RedirectResponse)
async def add_item(name: str = Form(...), description: str = Form(...), price: float = Form(...)):
    item = {"name": name, "description": description, "price": price}
    supabase.table("items").insert(item).execute()
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete/{item_id}", response_class=RedirectResponse)
async def delete_item(item_id: int):
    supabase.table("items").delete().eq("id", item_id).execute()
    return RedirectResponse(url="/", status_code=303)

@app.post("/edit/{item_id}", response_class=RedirectResponse)
async def edit_item(item_id: int, name: str = Form(...), description: str = Form(...), price: float = Form(...)):
    item = {"name": name, "description": description, "price": price}
    supabase.table("items").update(item).eq("id", item_id).execute()
    return RedirectResponse(url="/", status_code=303)