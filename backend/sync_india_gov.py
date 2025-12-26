from app.database import SessionLocal
from app.models import Scheme
from app.services.govt_html_service import fetch_schemes_from_india_gov

def sync():
    db = SessionLocal()

    schemes = fetch_schemes_from_india_gov()

    for s in schemes:
        exists = db.query(Scheme).filter(
            Scheme.scheme_name == s["scheme_name"]
        ).first()

        if exists:
            continue

        db.add(
            Scheme(
                scheme_name=s["scheme_name"],
                official_url=s["official_url"]
            )
        )

    db.commit()
    db.close()

    print(f"✅ Synced {len(schemes)} schemes")


if __name__ == "__main__":
    sync()
