# FastAPI PDF Text Extractor

This is a simple FastAPI-based API to upload PDF files and extract their text content.

## 📁 Project Structure
![img.png](img.png)
- Upload PDF files via API
- Extracts text from uploaded PDF
- Returns text in JSON response

## ⚙️ Requirements

- `Python 3.8+`
- `fastapi`
- `uvicorn`
- `PyPDF2`
- `fastapi~=0.115.12`
- `python-multipart`
-  `PyMuPDF`
- `jinja2`
- `fitz~=0.0.1.dev2`
## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/your-username/fastapi_pdf_extractor.git
cd fastapi_pdf_extractor

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

 Running the API
 
uvicorn app.main:app --reload

Open your browser and go to:
👉 http://127.0.0.1:8000/docs

🧪 API Usage
POST /extract_text/
Upload a PDF file and get the extracted text.

Example via Swagger UI:
Go to /docs

Click "Try it out"

Upload a .pdf file

Click "Execute"

curl -X 'POST' \
  'http://127.0.0.1:8000/extract_text/' \
  -F 'file=@sample.pdf'
for example
main.py
python
from fastapi import FastAPI, UploadFile, File
from app.utils.pdf_utils import extract_text_from_pdf

app = FastAPI()

@app.post("/extract_text/")
async def extract_text(file: UploadFile = File(...)):
    text = await extract_text_from_pdf(file)
    return {"filename": file.filename, "text": text}