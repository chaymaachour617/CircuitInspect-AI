from sqlalchemy.orm import Session

from app.models.qrcode import QRCode
from app.schemas.qrcode import QRCodeCreate, QRCodeUpdate


class QRCodeRepository:

    @staticmethod
    def create(db: Session, qr_data: QRCodeCreate):

        qr_code = QRCode(
            code=qr_data.code,
            image_path=qr_data.image_path,
            pcb_id=qr_data.pcb_id,
        )

        db.add(qr_code)
        db.commit()
        db.refresh(qr_code)

        return qr_code

    @staticmethod
    def get_by_id(db: Session, qr_id: int):

        return db.query(QRCode).filter(QRCode.id == qr_id).first()

    @staticmethod
    def get_by_code(db: Session, code: str):

        return db.query(QRCode).filter(QRCode.code == code).first()

    @staticmethod
    def get_by_pcb_id(db: Session, pcb_id: int):

        return db.query(QRCode).filter(QRCode.pcb_id == pcb_id).first()

    @staticmethod
    def get_all(db: Session):

        return db.query(QRCode).all()

    @staticmethod
    def update(db: Session, qr_id: int, qr_data: QRCodeUpdate):

        qr_code = db.query(QRCode).filter(QRCode.id == qr_id).first()

        if qr_code is None:
            return None

        update_data = qr_data.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(qr_code, key, value)

        db.commit()
        db.refresh(qr_code)

        return qr_code

    @staticmethod
    def delete(db: Session, qr_id: int):

        qr_code = db.query(QRCode).filter(QRCode.id == qr_id).first()

        if qr_code is None:
            return False

        db.delete(qr_code)
        db.commit()

        return True