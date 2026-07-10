from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base, SessionLocal
from models import Drawing
from services.ocr_service import extract_text_from_pdf
from services.metadata_service import extract_metadata


import os
import shutil

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Upload folder
UPLOAD_FOLDER = "upload/pdf"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "AI Drawing Upload & Review API"}


@app.post("/api/v1/drawings/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        # Save uploaded file
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # OCR
        ocr_text = extract_text_from_pdf(file_path)

        # Metadata Extraction
        metadata = extract_metadata(ocr_text)

        # Database
        db = SessionLocal()

        drawing = Drawing(
            package_id=1,
            title=file.filename,
            revision=metadata.get("revision"),
            file_path=file_path,
            metadata_json=metadata,
            ocr_text=ocr_text
        )

        db.add(drawing)
        db.commit()
        db.refresh(drawing)
        db.close()

        return {
            "message": "File uploaded successfully",
            "filename": file.filename,
            "ocr_text": ocr_text,
            "metadata": metadata
        }

    except Exception as e:
        return {
            "error": str(e)
        }


# 👇 ADD THIS NEW API BELOW THE UPLOAD API

@app.get("/api/v1/drawings")
def get_drawings():
    db = SessionLocal()

    drawings = db.query(Drawing).all()

    result = []

    for drawing in drawings:
        result.append({
            "id": drawing.id,
            "title": drawing.title,
            "revision": drawing.revision,
            "ocr_text": drawing.ocr_text,
            "metadata_json": drawing.metadata_json,
            "file_path": drawing.file_path
        })

    db.close()

    return result
