"""
Inspection AI Routes

Author : Chayma Achour
Project : CircuitInspect AI
"""

from __future__ import annotations

import base64
import traceback

import cv2
import numpy as np

from fastapi import APIRouter, File, HTTPException, UploadFile

try:
    from app.services.inspection_ai_service import InspectionAIService
except ImportError:
    from backend.app.services.inspection_ai_service import InspectionAIService


router = APIRouter(
    prefix="/inspection",
    tags=["Inspection AI"],
)


def cv2_to_base64(mat: np.ndarray | None) -> str | None:
    """Converts OpenCV ndarray image to base64 PNG data URI string."""
    if mat is None or not isinstance(mat, np.ndarray) or mat.size == 0:
        return None
    try:
        success, buffer = cv2.imencode(".png", mat)
        if not success:
            return None
        b64_str = base64.b64encode(buffer).decode("utf-8")
        return f"data:image/png;base64,{b64_str}"
    except Exception:
        return None


def sanitize_for_json(obj):
    """
    Recursively converts numpy types (int32, int64, float32, float64, ndarray),
    enums, tuples, and custom dicts into native Python primitives for JSON response serialization.
    """
    if isinstance(obj, dict):
        return {str(k): sanitize_for_json(v) for k, v in obj.items()}
    elif isinstance(obj, (list, tuple, set)):
        return [sanitize_for_json(v) for v in obj]
    elif isinstance(obj, (np.integer, np.int32, np.int64, np.int16, np.int8)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float32, np.float64, np.float16)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return sanitize_for_json(obj.tolist())
    elif isinstance(obj, np.bool_):
        return bool(obj)
    elif hasattr(obj, "value"):
        return obj.value
    elif hasattr(obj, "to_dict"):
        return sanitize_for_json(obj.to_dict())
    return obj


# ==========================================================
# SERVICE
# ==========================================================

inspection_service = InspectionAIService()

# ==========================================================
# RUN INSPECTION
# ==========================================================


@router.post("/run")
async def run_inspection(
    image: UploadFile = File(...),
    golden_image: UploadFile | None = File(None),
):
    try:
        # --------------------------------------------------
        # Read PCB Image
        # --------------------------------------------------
        image_bytes = await image.read()
        image_array = np.frombuffer(image_bytes, np.uint8)
        image_cv = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        if image_cv is None:
            raise HTTPException(
                status_code=400,
                detail="Invalid PCB Image.",
            )

        # --------------------------------------------------
        # Read Golden Image (Fallback to PCB image if not provided)
        # --------------------------------------------------
        golden_cv = None
        if golden_image is not None:
            golden_bytes = await golden_image.read()
            if golden_bytes:
                golden_array = np.frombuffer(golden_bytes, np.uint8)
                golden_cv = cv2.imdecode(golden_array, cv2.IMREAD_COLOR)

        if golden_cv is None:
            golden_cv = image_cv.copy()

        # --------------------------------------------------
        # AI Inspection
        # --------------------------------------------------
        result = inspection_service.run(
            image=image_cv,
            golden_image=golden_cv,
        )

        # --------------------------------------------------
        # Convert Images to Base64 Data URIs
        # --------------------------------------------------
        golden_b64 = cv2_to_base64(golden_cv)
        inspected_b64 = cv2_to_base64(image_cv)
        aligned_b64 = cv2_to_base64(result.geometry_result.aligned_image)
        difference_b64 = cv2_to_base64(result.geometry_result.difference_image)

        # --------------------------------------------------
        # Build Response
        # --------------------------------------------------
        if hasattr(result, "to_dict"):
            raw_dict = result.to_dict()
        else:
            raw_dict = result.__dict__

        response_payload = sanitize_for_json(raw_dict)
        response_payload["golden_image_url"] = golden_b64
        response_payload["inspected_image_url"] = inspected_b64
        response_payload["aligned_image_url"] = aligned_b64 or inspected_b64
        response_payload["difference_image_url"] = difference_b64
        response_payload["warp_image_url"] = aligned_b64 or inspected_b64

        return response_payload

    except HTTPException:
        raise
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )