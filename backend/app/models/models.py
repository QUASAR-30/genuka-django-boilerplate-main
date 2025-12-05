from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Company(Base):
    __tablename__ = "companies"

    id = Column(String(255), primary_key=True)  # Genuka Company ID
    name = Column(String(255))
    email = Column(String(255))
    handle = Column(String(255))
    logo_url = Column(String(1024))

    # OAuth Tokens
    access_token = Column(Text)
    refresh_token = Column(Text)
    token_expires_at = Column(DateTime)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class TrustScore(Base):
    __tablename__ = "trustscores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(String(255), index=True)
    score = Column(Integer)  # 0-1000

    # Metrics
    total_revenue = Column(Float)
    average_basket = Column(Float)
    order_count = Column(Integer)
    customer_count = Column(Integer)

    calculated_at = Column(DateTime, default=datetime.utcnow)
