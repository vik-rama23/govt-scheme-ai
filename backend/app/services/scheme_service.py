from sqlalchemy.orm import Session
from datetime import datetime
from app.models import Scheme

ALLOWED_FIELDS = {
    "scheme_code",
    "scheme_name",
    "ministry",
    "benefits",
    "eligibility",
    "application_process",
    "official_url",
    "scheme_type",
    "state_name",
    "category",
}

REQUIRED_FIELDS = {
    "scheme_code",
    "scheme_name",
}

def is_valid_scheme(data: dict) -> bool:
    """
    Minimal validation:
    - Must be dict
    - Must contain required fields
    """
    if not isinstance(data, dict):
        return False

    if not REQUIRED_FIELDS.issubset(data.keys()):
        return False

    return True

def upsert_schemes(db: Session, schemes: list):
    saved = 0

    print("Schemes received for insert:", len(schemes))

    for data in schemes:
        print("Inserting scheme:", data["scheme_name"])

        scheme = db.query(Scheme).filter(
            Scheme.scheme_code == data["scheme_code"]
        ).first()

        if scheme:
            for key, value in data.items():
                setattr(scheme, key, value)
        else:
            scheme = Scheme(**data, is_active=True)
            db.add(scheme)

        saved += 1

    db.commit()
    print("Total schemes saved:", saved)

    return saved
