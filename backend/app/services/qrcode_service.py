from sqlalchemy.orm import Session

from app.repositories.qrcode_repository import QRCodeRepository
from app.repositories.pcb_repository import PCBRepository
from app.schemas.qrcode import QRCodeCreate, QRCodeUpdate


class QRCodeService:

    @staticmethod
    def create_qrcode(db: Session, qr_data: QRCodeCreate):

        # Vérifier si le code QR existe déjà
        existing_code = QRCodeRepository.get_by_code(db, qr_data.code)

        if existing_code:
            raise ValueError("This QR Code already exists.")

        # Vérifier que le PCB existe
        pcb = PCBRepository.get_by_id(db, qr_data.pcb_id)

        if pcb is None:
            raise ValueError("PCB not found.")

        # Vérifier que le PCB ne possède pas déjà un QR Code
        existing_qr = QRCodeRepository.get_by_pcb_id(db, qr_data.pcb_id)

        if existing_qr:
            raise ValueError("This PCB already has a QR Code.")

        return QRCodeRepository.create(db, qr_data)

    @staticmethod
    def get_qrcode(db: Session, qr_id: int):

        return QRCodeRepository.get_by_id(db, qr_id)

    @staticmethod
    def get_all_qrcodes(db: Session):

        return QRCodeRepository.get_all(db)

    @staticmethod
    def update_qrcode(db: Session, qr_id: int, qr_data: QRCodeUpdate):

        return QRCodeRepository.update(db, qr_id, qr_data)

    @staticmethod
    def delete_qrcode(db: Session, qr_id: int):

        return QRCodeRepository.delete(db, qr_id)