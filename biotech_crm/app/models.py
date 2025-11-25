from sqlalchemy import Column, String, Integer, Date, DateTime, ForeignKey, Numeric, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

from .database import Base

def uuid4() -> str:
    return str(uuid.uuid4())

class Account(Base):
    __tablename__ = "accounts"

    id = Column(String, primary_key=True, default=uuid4)
    name = Column(String, nullable=False)
    country = Column(String)
    website = Column(String)
    notes = Column(Text)

    contacts = relationship("Contact", back_populates="account", cascade="all, delete-orphan")
    biospecimens = relationship("Biospecimen", back_populates="account")


class Contact(Base):
    __tablename__ = "contacts"

    id = Column(String, primary_key=True, default=uuid4)
    account_id = Column(String, ForeignKey("accounts.id"))
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String)
    phone = Column(String)
    job_title = Column(String)

    account = relationship("Account", back_populates="contacts")


class Biospecimen(Base):
    __tablename__ = "biospecimens"

    id = Column(String, primary_key=True, default=uuid4)
    account_id = Column(String, ForeignKey("accounts.id"), nullable=True)
    product_type = Column(String)  # HPL, TG, RF, TPO, Serum…
    lot_number = Column(String, nullable=False)
    disease_state = Column(String)
    volume_ml = Column(Numeric)
    status = Column(String, default="available")  # available, reserved, sold, etc.
    collection_date = Column(Date, nullable=True)

    account = relationship("Account", back_populates="biospecimens")
    qc_tests = relationship("QCTest", back_populates="biospecimen", cascade="all, delete-orphan")


class QCTest(Base):
    __tablename__ = "qc_tests"

    id = Column(String, primary_key=True, default=uuid4)
    biospecimen_id = Column(String, ForeignKey("biospecimens.id"))
    test_name = Column(String, nullable=False)
    method = Column(String)
    result_value = Column(Numeric)
    result_unit = Column(String)
    passed = Column(Boolean)

    biospecimen = relationship("Biospecimen", back_populates="qc_tests")


class Order(Base):
    __tablename__ = "orders"

    id = Column(String, primary_key=True, default=uuid4)
    account_id = Column(String, ForeignKey("accounts.id"), nullable=False)
    ordered_by_contact_id = Column(String, ForeignKey("contacts.id"), nullable=True)
    order_date = Column(Date, default=datetime.utcnow)
    status = Column(String, default="confirmed")  # draft, confirmed, in_production, shipped, completed, cancelled
    total_value = Column(Numeric)
    currency = Column(String, default="USD")
    purchase_order = Column(String)  # customer PO

    account = relationship("Account")
    ordered_by_contact = relationship("Contact")
    lines = relationship("OrderLine", back_populates="order", cascade="all, delete-orphan")
    shipments = relationship("Shipment", back_populates="order", cascade="all, delete-orphan")


class OrderLine(Base):
    __tablename__ = "order_lines"

    id = Column(String, primary_key=True, default=uuid4)
    order_id = Column(String, ForeignKey("orders.id"), nullable=False)
    biospecimen_id = Column(String, ForeignKey("biospecimens.id"), nullable=True)
    description = Column(String)
    quantity_units = Column(Integer, default=1)
    volume_per_unit_ml = Column(Numeric)
    price_per_unit = Column(Numeric)
    line_total = Column(Numeric)

    order = relationship("Order", back_populates="lines")
    biospecimen = relationship("Biospecimen")


class Shipment(Base):
    __tablename__ = "shipments"

    id = Column(String, primary_key=True, default=uuid4)
    order_id = Column(String, ForeignKey("orders.id"), nullable=False)
    shipped_at = Column(DateTime, nullable=True)
    tracking_number = Column(String)
    courier = Column(String)  # FedEx, DHL, etc.
    ship_from = Column(String)
    ship_to = Column(String)
    temperature_req = Column(String)  # "Dry ice", "2-8C"
    status = Column(String, default="pending")  # pending, shipped, delivered, issue

    order = relationship("Order", back_populates="shipments")
