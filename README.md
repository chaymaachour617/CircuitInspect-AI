# 🚀 CircuitInspect AI

> **Industrial AI Platform for Automated Optical Inspection (AOI) of Printed Circuit Boards (PCB)**

![Python](https://img.shields.io/badge/Python-3.13-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688)
![React](https://img.shields.io/badge/React-Frontend-61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-336791)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Object%20Detection-red)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![PaddleOCR](https://img.shields.io/badge/PaddleOCR-OCR-orange)

---

# 📖 Overview

CircuitInspect AI is an end-to-end industrial inspection platform designed for **Automated Optical Inspection (AOI)** of Printed Circuit Boards.

The system combines modern Computer Vision, Deep Learning, OCR, Geometry Analysis and a Full Stack Web Application to automatically inspect PCBs, detect manufacturing defects and generate inspection reports.

The project was developed as an industrial AI engineering project.

---

# ✨ Features

## Authentication

- Secure Login
- User Management

---

## PCB Management

- Create PCB
- Update PCB
- Delete PCB
- Search PCB
- Store Reference Images

---

## AI Inspection

- Upload PCB Image
- Automatic Geometry Alignment
- YOLOv8 Defect Detection
- OCR Text Extraction
- QR / Barcode Recognition
- Inspection Status

---

## Geometry Analysis

- ORB Feature Detection
- Feature Matching
- Homography Estimation
- Perspective Correction
- Difference Analysis

---

## OCR

- PaddleOCR
- EasyOCR
- Tesseract

---

## Reports

- PDF Report Generation
- Inspection History
- Report Management

---

## Dashboard

- Production KPIs
- Defect Statistics
- Recent Inspections
- Quality Indicators

---

# 🏗 Architecture

```
                React + TypeScript
                       │
                 REST API
                       │
                 FastAPI Backend
                       │
     ┌──────────┬────────────┬────────────┐
     │          │            │            │
 Geometry     YOLOv8       OCR      Barcode
 Analysis   Detection    PaddleOCR  Scanner
     │          │            │            │
     └──────────┴────────────┴────────────┘
                       │
                PostgreSQL Database
```

---

# 🛠 Technology Stack

## Frontend

- React
- TypeScript
- Vite
- React Router
- Axios
- Lucide React

## Backend

- FastAPI
- SQLAlchemy
- Alembic
- PostgreSQL

## AI

- YOLOv8
- OpenCV
- PaddleOCR
- EasyOCR
- Tesseract

## Database

- PostgreSQL

---

# 🔄 Inspection Pipeline

```
Upload PCB Image

↓

Geometry Alignment

↓

YOLOv8 Detection

↓

OCR

↓

Barcode Detection

↓

Fusion

↓

Inspection Report

↓

Database

↓

Dashboard
```

---

# 📂 Project Structure

```
CircuitInspect-AI/

├── backend/
├── frontend/
├── ai/
├── detection/
├── geometry/
├── barcode/
├── inspection/
├── ocr/
├── services/
├── tests/
├── models/
└── training/
```

---

# ⚙ Installation

## Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

---

# 📸 Screenshots

Coming soon.

- Login
- Dashboard
- PCB Management
- AI Inspection
- Reports
- History

---

# 📌 Future Improvements

- RAG-based troubleshooting assistant
- LLM integration
- Multi-camera inspection
- Real-time inference
- Docker deployment
- CI/CD pipeline

---

# 👩‍💻 Author

**Oumaima Achour**

ICT Engineering Student – SUP'COM

Artificial Intelligence • Computer Vision • Deep Learning • Full Stack Development

---

# 📄 License

This project was developed for academic and research purposes.
