"""
Test Bounding Box Converter

Author : Chayma Achour
Project : CircuitInspect AI
"""

from datasets.scripts.converter.bbox_converter import (
    BoundingBoxConverter,
)

from datasets.scripts.converter.models import (
    BoundingBox,
)


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:

    bbox = BoundingBox(

        xmin=466,

        ymin=441,

        xmax=493,

        ymax=470,

        class_id=3,
    )

    yolo_bbox = BoundingBoxConverter.to_yolo(

        bbox=bbox,

        image_width=640,

        image_height=640,
    )

    print()

    print("=" * 50)

    print("BOUNDING BOX CONVERTER TEST")

    print("=" * 50)

    print()

    print("Input Bounding Box")

    print("--------------------------")

    print(bbox)

    print()

    print("YOLO Bounding Box")

    print("--------------------------")

    print(yolo_bbox)

    print()

    print("=" * 50)

    print("Test completed successfully.")

    print("=" * 50)


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()