from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from databases import Database
from starlette.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI()


@app.get("/")
def read_root():
    return {"status": "ok"}


# For prototype, use SQLite in memory DB (replace with Postgres in prod)
DATABASE_URL = "sqlite+aiosqlite:///./test.db"
database = Database(DATABASE_URL)

templates = Jinja2Templates(directory="app/templates")
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# CORS for frontend JS calls
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)

# Simple in-memory "professional translations"
PRO_TRANSLATIONS = {
    "en": {"welcome": "Welcome! Scan and sign up."},
    "es": {"welcome": "¡Bienvenido! Escanee y regístrese."},
    "fr": {"welcome": "Bienvenue! Scannez et inscrivez-vous."},
}

async def get_translation(lang_code: str):
    # Simulate fetching professional translation or fallback to English
    return PRO_TRANSLATIONS.get(lang_code, PRO_TRANSLATIONS["en"])

@app.on_event("startup")
async def startup():
    await database.connect()
    # Create tables (very simple)
    query = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        dob TEXT NOT NULL,
        contact_info TEXT NOT NULL,
        UNIQUE(first_name, dob, contact_info)
    );
    CREATE TABLE IF NOT EXISTS consents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        consent_timestamp TEXT NOT NULL,
        ip_address TEXT,
        consent_given INTEGER NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    );
    """
    # SQLite can't do multiple statements in one execute; split:
    for stmt in query.strip().split(";"):
        if stmt.strip():
            await database.execute(stmt)

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request, lang: str = None):
    # Detect lang or fallback English
    if not lang:
        accept_lang = request.headers.get("accept-language", "en")
        lang = accept_lang.split(",")[0].split("-")[0]
    translation = await get_translation(lang)
    return templates.TemplateResponse("index.html", {"request": request, "lang": lang, "t": translation})

class DetectLangRequest(BaseModel):
    text: str

@app.post("/detect-language")
async def detect_language(req: DetectLangRequest):
    # Mocked language detection (in prod call AI API)
    text = req.text.lower()
    if any(w in text for w in ["hola", "gracias"]):
        return {"lang": "es"}
    if any(w in text for w in ["bonjour", "merci"]):
        return {"lang": "fr"}
    return {"lang": "en"}

@app.post("/submit-consent")
async def submit_consent(
    request: Request,
    first_name: str = Form(...),
    dob: str = Form(...),
    contact_info: str = Form(...),
    consent_given: bool = Form(...)
):
    if not consent_given:
        raise HTTPException(status_code=400, detail="Consent required")
    query_user = """
        INSERT OR IGNORE INTO users (first_name, dob, contact_info) VALUES (:first_name, :dob, :contact_info);
    """
    await database.execute(query_user, values={"first_name": first_name, "dob": dob, "contact_info": contact_info})
    # Get user id
    user_id = await database.fetch_val(
        "SELECT id FROM users WHERE first_name = :first_name AND dob = :dob AND contact_info = :contact_info",
        values={"first_name": first_name, "dob": dob, "contact_info": contact_info}
    )
    query_consent = """
        INSERT INTO consents (user_id, consent_timestamp, ip_address, consent_given) 
        VALUES (:user_id, datetime('now'), :ip, :consent_given);
    """
    ip = request.client.host
    await database.execute(query_consent, values={"user_id": user_id, "ip": ip, "consent_given": 1})
    return JSONResponse({"status": "success"})

