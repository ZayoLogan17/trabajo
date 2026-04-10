from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

import models, schemas, crud
from database import engine, SessionLocal, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/products")
def create(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db, product)

@app.get("/products")
def get_all(db: Session = Depends(get_db)):
    return crud.get_products(db)

@app.get("/products/{id}")
def get_one(id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product

@app.put("/products/{id}")
def update(id: int, product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.update_product(db, id, product)

@app.delete("/products/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    crud.delete_product(db, id)
    return {"message": "deleted"}