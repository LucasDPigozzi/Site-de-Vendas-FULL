
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import User, Product

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# AUTH
@router.post("/register")
def register(user: dict, db: Session = Depends(get_db)):
    new_user = User(email=user["email"], password=user["password"])
    db.add(new_user)
    db.commit()
    return {"msg": "User created"}

# PRODUCTS
@router.post("/products")
def create_product(product: dict, db: Session = Depends(get_db)):
    p = Product(name=product["name"], price=product["price"])
    db.add(p)
    db.commit()
    return {"msg": "Product added"}

@router.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()
