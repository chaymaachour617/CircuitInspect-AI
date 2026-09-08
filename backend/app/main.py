"""
Main entry point of CircuitInspect AI Backend.

Author : Chayma Achour
Project : CircuitInspect AI
"""

import sys
from pathlib import Path

# ==========================================================
# ADD BACKEND AND PROJECT ROOT TO PYTHON PATH
# ==========================================================

backend_dir = Path(__file__).resolve().parent.parent
project_root = backend_dir.parent

if str(backend_dir) not in sys.path:
    sys.path.insert(0, str(backend_dir))
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ==========================================================
# IMPORT ROUTERS
# ==========================================================

try:
    from app.api.auth_router import router as auth_router
    from app.api.user_router import router as user_router
    from app.api.pcb_routes import router as pcb_router
    from app.api.qrcode_routes import router as qrcode_router
    from app.api.component_routes import router as component_router
    from app.api.defect_routes import router as defect_router
    from app.api.geometry_routes import router as geometry_router
    from app.api.inspection_routes import router as inspection_router
    from app.api.ocr_result_routes import router as ocr_router
    from app.api.report_routes import router as report_router
    from app.api.image_router import router as image_router
    from app.api.inspection_ai_routes import router as inspection_ai_router
except ImportError:
    from backend.app.api.auth_router import router as auth_router
    from backend.app.api.user_router import router as user_router
    from backend.app.api.pcb_routes import router as pcb_router
    from backend.app.api.qrcode_routes import router as qrcode_router
    from backend.app.api.component_routes import router as component_router
    from backend.app.api.defect_routes import router as defect_router
    from backend.app.api.geometry_routes import router as geometry_router
    from backend.app.api.inspection_routes import router as inspection_router
    from backend.app.api.ocr_result_routes import router as ocr_router
    from backend.app.api.report_routes import router as report_router
    from backend.app.api.image_router import router as image_router
    from backend.app.api.inspection_ai_routes import router as inspection_ai_router

# ==========================================================
# FASTAPI APPLICATION
# ==========================================================

app = FastAPI(
    title="CircuitInspect AI",
    description="Industrial PCB Inspection Platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================================
# ROOT
# ==========================================================


@app.get("/", tags=["Root"])
def root():

    return {
        "application": "CircuitInspect AI",
        "version": "1.0.0",
        "status": "Running",
    }


# ==========================================================
# REGISTER ROUTERS
# ==========================================================

app.include_router(auth_router)

app.include_router(user_router)

app.include_router(pcb_router)

app.include_router(qrcode_router)

app.include_router(component_router)

app.include_router(defect_router)

app.include_router(geometry_router)

app.include_router(inspection_router)

app.include_router(ocr_router)

app.include_router(report_router)

app.include_router(image_router)

# -------------------------
# NEW AI INSPECTION ROUTE
# -------------------------

app.include_router(inspection_ai_router)