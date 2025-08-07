from fastapi import APIRouter, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from app.services.extract import extract_text_from_pdf
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("upload.html", {"request": request})


@router.post("/extract/")
async def extract_pdf(file: UploadFile = File(...)):
    if file.filename.endswith(".pdf"):
        content = await file.read()
        text = extract_text_from_pdf(content)
        return {"filename": file.filename, "text": text}
    return {"error": "Only PDF files are supported"}

