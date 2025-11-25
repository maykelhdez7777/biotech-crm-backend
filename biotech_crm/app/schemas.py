from pydantic import BaseModel
from typing import Optional, List

# Account

class AccountBase(BaseModel):
    name: str
    country: Optional[str] = None
    website: Optional[str] = None
    notes: Optional[str] = None

class AccountCreate(AccountBase):
    pass

class Account(AccountBase):
    id: str

    class Config:
        orm_mode = True


# Contact

class ContactBase(BaseModel):
    first_name: str
    last_name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    job_title: Optional[str] = None

class ContactCreate(ContactBase):
    account_id: str

class Contact(ContactBase):
    id: str

    class Config:
        orm_mode = True


# Biospecimen

class BiospecimenBase(BaseModel):
    product_type: str
    lot_number: str
    disease_state: Optional[str] = None
    volume_ml: float
    status: Optional[str] = "available"
    account_id: Optional[str] = None

class BiospecimenCreate(BiospecimenBase):
    pass

class Biospecimen(BiospecimenBase):
    id: str

    class Config:
        orm_mode = True


# QC Test

class QCTestBase(BaseModel):
    test_name: str
    method: Optional[str] = None
    result_value: float
    result_unit: Optional[str] = None
    passed: Optional[bool] = None

class QCTestCreate(QCTestBase):
    biospecimen_id: str

class QCTest(QCTestBase):
    id: str

    class Config:
        orm_mode = True


# Order / OrderLine / Shipment

class OrderLineBase(BaseModel):
    biospecimen_id: Optional[str] = None
    description: Optional[str] = None
    quantity_units: int = 1
    volume_per_unit_ml: Optional[float] = None
    price_per_unit: Optional[float] = None
    line_total: Optional[float] = None

class OrderLineCreate(OrderLineBase):
    order_id: str

class OrderLine(OrderLineBase):
    id: str

    class Config:
        orm_mode = True


class OrderBase(BaseModel):
    account_id: str
    ordered_by_contact_id: Optional[str] = None
    status: Optional[str] = "confirmed"
    total_value: Optional[float] = None
    currency: Optional[str] = "USD"
    purchase_order: Optional[str] = None

class OrderCreate(OrderBase):
    pass

class Order(OrderBase):
    id: str
    lines: List[OrderLine] = []

    class Config:
        orm_mode = True


class ShipmentBase(BaseModel):
    order_id: str
    tracking_number: Optional[str] = None
    courier: Optional[str] = None
    ship_from: Optional[str] = None
    ship_to: Optional[str] = None
    temperature_req: Optional[str] = None
    status: Optional[str] = "pending"

class ShipmentCreate(ShipmentBase):
    pass

class Shipment(ShipmentBase):
    id: str

    class Config:
        orm_mode = True
