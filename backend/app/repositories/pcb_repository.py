from sqlalchemy.orm import Session

from app.models.pcb import PCB
from app.schemas.pcb import PCBCreate, PCBUpdate


class PCBRepository:

    @staticmethod
    def create(db: Session, pcb_data: PCBCreate):

        pcb = PCB(
            pcb_code=pcb_data.pcb_code,
            model=pcb_data.model,
            version=pcb_data.version,
            manufacturer=pcb_data.manufacturer,
            description=pcb_data.description,
            reference_image=pcb_data.reference_image,
        )

        db.add(pcb)
        db.commit()
        db.refresh(pcb)

        return pcb

    @staticmethod
    def get_by_id(db: Session, pcb_id: int):

        return db.query(PCB).filter(PCB.id == pcb_id).first()

    @staticmethod
    def get_by_code(db: Session, pcb_code: str):

        return db.query(PCB).filter(PCB.pcb_code == pcb_code).first()

    @staticmethod
    def get_all(db: Session):

        return db.query(PCB).all()

    @staticmethod
    def update(db: Session, pcb_id: int, pcb_data: PCBUpdate):

        pcb = db.query(PCB).filter(PCB.id == pcb_id).first()

        if pcb is None:
            return None

        update_data = pcb_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(pcb, key, value)

        db.commit()
        db.refresh(pcb)

        return pcb

    @staticmethod
    def delete(db: Session, pcb_id: int):

        pcb = db.query(PCB).filter(PCB.id == pcb_id).first()

        if pcb is None:
            return False

        db.delete(pcb)
        db.commit()

        return True