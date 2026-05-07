from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from models.customer import Customer
from services.ingestion import run_ingestion
import models.customer

# We disable auto-creation here to let dlt manage the table schema
# Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Pipeline Service")

@app.get("/api/health")
def health():
    return {"status": "healthy"}

@app.post("/api/ingest")
def trigger_ingestion(db: Session = Depends(get_db)):
    try:
        run_ingestion()
        count = db.query(Customer).count()
        return {
            "status": "success",
            "records_processed": count
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/customers")
def get_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    offset = (page - 1) * limit
    customers = db.query(Customer).offset(offset).limit(limit).all()
    total = db.query(Customer).count()
    
    return {
        "data": customers,
        "total": total,
        "page": page,
        "limit": limit
    }

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer
