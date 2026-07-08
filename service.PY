from pydantic import BaseModel, Field, validator

class ParkingSlotCreate(BaseModel):
    slot_code: str
    zone_name: str = Field(..., min_length=3)
    max_weight: int = Field(..., gt=0) # Phải lớn hơn 0

    @validator('zone_name')
    def zone_name_not_empty(cls, v):
        if not v.strip():
            raise ValueError('zone_name không được để trống')
        return v