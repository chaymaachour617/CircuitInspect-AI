from sqlalchemy.orm import Session

from app.repositories.inspection_repository import (
    InspectionRepository
)
from app.repositories.pcb_repository import PCBRepository
from app.schemas.inspection import (
    InspectionCreate,
    InspectionUpdate
)


class InspectionService:

    @staticmethod
    def create_inspection(
        db: Session,
        inspection_data: InspectionCreate
    ):

        pcb = PCBRepository.get_by_id(
            db,
            inspection_data.pcb_id
        )

        if pcb is None:
            raise ValueError(
                "PCB not found."
            )

        return InspectionRepository.create(
            db,
            inspection_data
        )

    @staticmethod
    def get_inspection(
        db: Session,
        inspection_id: int
    ):
        return InspectionRepository.get_by_id(
            db,
            inspection_id
        )

    @staticmethod
    def get_all_inspections(
        db: Session
    ):
        return InspectionRepository.get_all(
            db
        )

    @staticmethod
    def update_inspection(
        db: Session,
        inspection_id: int,
        inspection_data: InspectionUpdate
    ):
        return InspectionRepository.update(
            db,
            inspection_id,
            inspection_data
        )

    @staticmethod
    def delete_inspection(
        db: Session,
        inspection_id: int
    ):
        return InspectionRepository.delete(
            db,
            inspection_id
        )