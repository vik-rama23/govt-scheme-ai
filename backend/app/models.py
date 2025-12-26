from sqlalchemy import Column, Integer, String, Text, Boolean, Date
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Scheme(Base):
    __tablename__ = "schemes"

    id = Column(Integer, primary_key=True)
    scheme_name = Column(String(255), nullable=False)
    ministry = Column(String(500))
    official_url = Column(String(500))
    category = Column(String(100))
    scheme_type = Column(String(50))
    state_name = Column(String(100))
    is_active = Column(Boolean, default=True)
    last_updated = Column(Date)
