from pydantic import BaseModel, Field, field_validator
import re


_PHONE_RE = re.compile(r"^\+?\d{7,15}$")


class PhoneAddressCreate(BaseModel):
    phone: str = Field(..., description="Phone number, желательно в формате E.164")
    address: str = Field(..., min_length=1, description="Address string")

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: str) -> str:
        v = v.strip()
        if not _PHONE_RE.match(v):
            raise ValueError("Invalid phone format")
        return v


class PhoneAddressUpdate(BaseModel):
    address: str = Field(..., min_length=1, description="New address")


class PhoneAddressOut(BaseModel):
    phone: str
    address: str
