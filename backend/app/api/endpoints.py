from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Company, TrustScore
from app.services.genuka_client import GenukaClient
from app.services.trustscore_calculator import TrustScoreCalculator
from app.config import settings
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

class TokenExchangeRequest(BaseModel):
    code: str

# Authentication / Identity
@router.post("/oauth/token")
def exchange_token(request: TokenExchangeRequest, db: Session = Depends(get_db)):
    client = GenukaClient()
    try:
        token_data = client.exchange_code_for_token(request.code)
        access_token = token_data['access_token']

        # Get Company Info
        company_info = client.get_company_info(access_token)
        company_id = company_info.get('id')

        if not company_id:
            raise HTTPException(status_code=400, detail="Could not retrieve company ID")

        # Upsert Company
        company = db.query(Company).filter(Company.id == company_id).first()
        if not company:
            company = Company(id=company_id)
            db.add(company)

        company.name = company_info.get('name')
        company.handle = company_info.get('handle')
        company.logo_url = company_info.get('logo_url') or company_info.get('logoUrl')
        company.access_token = access_token
        company.refresh_token = token_data.get('refresh_token')
        # Simplified token expiry handling for hackathon
        company.updated_at = datetime.utcnow()

        db.commit()
        db.refresh(company)

        return {
            "access_token": access_token, # Returning Genuka access token to frontend for simplicity in this architecture
            "company": {
                "id": company.id,
                "name": company.name,
                "logo_url": company.logo_url
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/auth/me")
def get_me(token: str, db: Session = Depends(get_db)):
    # In a real app, we would verify a session token issued by OUR backend.
    # Here, for the "Real Data First" strategy, we might rely on the Genuka token passed from frontend
    # OR we look up by the token if we stored it (which we did).

    company = db.query(Company).filter(Company.access_token == token).first()
    if not company:
        raise HTTPException(status_code=401, detail="Unauthorized")

    return {
        "id": company.id,
        "name": company.name,
        "logo_url": company.logo_url
    }


# TrustScore
@router.post("/trustscores/calculate")
def calculate_trustscore(token: str = Body(..., embed=True), db: Session = Depends(get_db)):
    """
    1. Retrieve access_token (passed from frontend for simplicity or looked up via session)
    2. Call GenukaClient
    3. Calculate Score
    4. Update DB
    5. Return JSON
    """
    # Verify company exists with this token
    company = db.query(Company).filter(Company.access_token == token).first()
    if not company:
        raise HTTPException(status_code=401, detail="Invalid token")

    calculator = TrustScoreCalculator()
    result = calculator.calculate_score(token)

    # Save score history
    trust_score = TrustScore(
        company_id=company.id,
        score=result['score'],
        total_revenue=result['metrics']['total_revenue'],
        average_basket=result['metrics']['average_basket'],
        order_count=result['metrics']['order_count'],
        customer_count=result['metrics']['customer_count']
    )
    db.add(trust_score)
    db.commit()

    return result
