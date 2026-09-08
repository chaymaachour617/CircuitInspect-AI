from sqlalchemy.orm import Session

from app.repositories.pcb_repository import PCBRepository
from app.schemas.pcb import PCBCreate, PCBUpdate


class PCBService:

    @staticmethod
    def create_pcb(db: Session, pcb_data: PCBCreate):

        existing_pcb = PCBRepository.get_by_code(db, pcb_data.pcb_code)

        if existing_pcb:
            raise ValueError(
                f"PCB with code '{pcb_data.pcb_code}' already exists."
            )

        return PCBRepository.create(db, pcb_data)

    @staticmethod
    def get_pcb(db: Session, pcb_id: int):

        return PCBRepository.get_by_id(db, pcb_id)

    @staticmethod
    def get_all_pcbs(db: Session):

        return PCBRepository.get_all(db)

    @staticmethod
    def update_pcb(
        db: Session,
        pcb_id: int,
        pcb_data: PCBUpdate
    ):

        return PCBRepository.update(
            db,
            pcb_id,
            pcb_data
        )

    @staticmethod
    def delete_pcb(
        db: Session,
        pcb_id: int
    ):

        return PCBRepository.delete(
            db,
            pcb_id
        )