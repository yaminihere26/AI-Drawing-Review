
from fastapi import FastAPI, UploadFile, File
from database import engine, Base
import models

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Day 3 Database Setup Completed"}

@app.post("/api/v1/drawings/upload")
async def upload_file(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "content_type": file.content_type
    }