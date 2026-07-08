from fastapi import FastAPI, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from datetime import datetime
from database import Base, engine, get_db
from model import ParkingSlotModel
from service import ParkingSlotCreate

Base.metadata.create_all(bind=engine)
app = FastAPI()

def standard_response(status_code, message, error, data, path):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }

@app.post("/parking-slots", status_code=201)
def create_slot(slot: ParkingSlotCreate, db: Session = Depends(get_db)):
    try:
        new_slot = ParkingSlotModel(**slot.dict())
        db.add(new_slot)
        db.commit()
        db.refresh(new_slot)
        return standard_response(201, "Thêm vị trí đỗ xe thành công", None, new_slot, "/parking-slots")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/parking-slots")
def get_all_slots(db: Session = Depends(get_db)):
    slots = db.query(ParkingSlotModel).all()
    return standard_response(200, "Lấy danh sách thành công", None, slots, "/parking-slots")

@app.get("/parking-slots/{slot_id}")
def get_slot_by_id(slot_id: int, db: Session = Depends(get_db)):
    slot = db.query(ParkingSlotModel).filter(ParkingSlotModel.id == slot_id).first()
    if not slot:
        raise HTTPException(status_code=404, detail=standard_response(404, "Parking slot not found", "Not Found", None, f"/parking-slots/{slot_id}"))
    return standard_response(200, "Lấy chi tiết thành công", None, slot, f"/parking-slots/{slot_id}")