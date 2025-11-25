from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from .routers import accounts, contacts, biospecimens, qc_tests, orders, shipments, tracking, coa

app = FastAPI(title="Biotech CRM + LIMS")

# CORS for local React dev server
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(accounts.router)
app.include_router(contacts.router)
app.include_router(biospecimens.router)
app.include_router(qc_tests.router)
app.include_router(orders.router)
app.include_router(shipments.router)
app.include_router(tracking.router)
app.include_router(coa.router)
