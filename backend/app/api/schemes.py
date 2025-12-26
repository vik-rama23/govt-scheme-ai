from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Scheme

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def get_all_schemes(db: Session = Depends(get_db)):
    schemes = db.query(Scheme).all()

    if not schemes:
        return {
            "message": "Schemes are being updated. Please try again later."
        }

    return [
        {
            "id": s.id,
            "scheme_name": s.scheme_name,
            "official_url": s.official_url,
            "category": s.category,
            "scheme_type": s.scheme_type,
            "state_name": s.state_name
        }
        for s in schemes
    ]
