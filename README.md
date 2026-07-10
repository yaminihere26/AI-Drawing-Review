# AI-Assisted Drawing Upload & Review

An AI-powered web application that automates the process of uploading engineering drawings, extracting metadata using Optical Character Recognition (OCR), and storing the extracted information in a PostgreSQL database. The project aims to reduce manual effort, improve data accuracy, and streamline engineering document management.

---

## Project Objectives

- Automate engineering drawing uploads.
- Extract metadata using OCR.
- Store extracted information in PostgreSQL.
- Provide a user-friendly dashboard for viewing drawing details.
- Build a scalable solution using modern web technologies.

---

## Features

### Completed

- FastAPI backend setup
- React frontend setup
- PostgreSQL database integration
- File upload API
- OCR integration using Tesseract
- Automatic metadata extraction
- Store OCR results in PostgreSQL
- Basic dashboard for displaying extracted information
- GitHub Actions CI workflow

---

## Upcoming Features

- AI-based drawing validation
- Drawing revision comparison
- Advanced metadata extraction
- Search and filter functionality
- User authentication
- Dashboard enhancements
- Export drawing reports
- Docker deployment improvements

---

## Technology Stack

### Backend
- Python 3.11
- FastAPI
- SQLAlchemy
- PostgreSQL
- Tesseract OCR
- PyMuPDF
- Pytesseract

### Frontend
- React.js
- HTML
- CSS
- JavaScript

### DevOps & Tools
- Git
- GitHub
- GitHub Actions
- Docker
- Visual Studio Code

---

## Project Structure

```text
AI-Drawing-Review/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── backend/
│   ├── services/
│   ├── upload/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── test_ocr.py
│   └── requirements.txt
│
├── frontend/
│
├── .gitignore
├── README.md
└── Dockerfile
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/yaminihere26/AI-Drawing-Review.git
```

### Backend Setup

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### Run the Backend

```bash
uvicorn main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

---

### Frontend Setup

```bash
cd frontend

npm install

npm start
```

---

## Workflow

1. Upload an engineering drawing.
2. OCR extracts text from the drawing.
3. Metadata such as Drawing Number, Revision, and Date is identified.
4. Extracted information is stored in PostgreSQL.
5. Results are displayed on the dashboard.

---

## Current Development Progress

### Week 1
- Development environment setup
- Backend API development
- Frontend setup
- PostgreSQL configuration
- File upload functionality

### Week 2
- OCR integration
- Metadata extraction
- Database storage
- Dashboard implementation

### Planned (Weeks 3 & 4)
- AI-assisted validation
- Drawing comparison
- UI improvements
- Report generation
- Performance optimization
- Final testing and documentation

---

## Project Status

**Status:** 🚧 In Progress

This project is currently under active development as part of a final-year engineering project. Additional AI features, optimizations, and improvements will be added in the remaining development phases.

---

## Future Scope

- AI-based quality checking
- Intelligent drawing recommendations
- Cloud deployment
- Multi-user support
- Advanced analytics dashboard
- Email notifications
- PDF report generation

---

## Acknowledgements

This project uses open-source technologies including FastAPI, React, PostgreSQL, Tesseract OCR, SQLAlchemy, and Docker to build an efficient engineering drawing review system.