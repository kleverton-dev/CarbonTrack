from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from typing import Literal
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

# DATABASE
DATABASE_URL = "sqlite:///./carbontrack.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# EMISSION FACTORS (DEMONSTRATIVE)
EMISSION_FACTORS = {
    "energy": 0.05,
    "fuel": 2.31,
    "transport": 0.12
}


# DATABASE MODEL
class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, nullable=False)
    consumption = Column(Float, nullable=False)
    emissions = Column(Float, nullable=False)


Base.metadata.create_all(bind=engine)

class ActivityCreate(BaseModel):
    category: Literal["energy", "fuel", "transport"]
    consumption: float = Field(gt=0, le=1_000_000, allow_inf_nan=False)

# RESPONSE SCHEMA (formato único de resposta para todos os endpoints)
class ActivityResponse(BaseModel):
    id: int
    category: str
    consumption: float
    emissions: float
    unit: str = "kgCO2e"

    model_config = ConfigDict(from_attributes=True)


# API
app = FastAPI(
    title="CarbonTrack QA Lab",
    description="Carbon emissions tracking API",
    version="0.2.0"
)

# ERRO 422 SEM ECOAR O VALOR RECEBIDO
# (se o valor for NaN/Infinity, ecoar quebra o JSON e vira erro 500)
@app.exception_handler(RequestValidationError)
async def validation_error_handler(request, exc):
    errors = [
        {"loc": e["loc"], "msg": e["msg"], "type": e["type"]}
        for e in exc.errors()
    ]
    return JSONResponse(status_code=422, content={"detail": errors})

# DATABASE SESSION
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {
        "message": "CarbonTrack QA Lab API funcionando!",
        "version": "0.2.0"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


# CREATE ACTIVITY
@app.post("/activities", status_code=201, response_model=ActivityResponse)
def create_activity(
    activity: ActivityCreate,
    db: Session = Depends(get_db)
):
    factor = EMISSION_FACTORS[activity.category]
    emissions = round(activity.consumption * factor, 2)

    new_activity = Activity(
        category=activity.category,
        consumption=activity.consumption,
        emissions=emissions
    )

    db.add(new_activity)
    db.commit()
    db.refresh(new_activity)

    return new_activity


# LIST ACTIVITIES
@app.get("/activities", response_model=list[ActivityResponse])
def list_activities(db: Session = Depends(get_db)):
    return db.query(Activity).all()


# GET ACTIVITY BY ID
@app.get("/activities/{activity_id}", response_model=ActivityResponse)
def get_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.query(Activity).filter(
        Activity.id == activity_id
    ).first()

    if activity is None:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    return activity


# DELETE ACTIVITY
@app.delete("/activities/{activity_id}")
def delete_activity(activity_id: int, db: Session = Depends(get_db)):
    activity = db.query(Activity).filter(
        Activity.id == activity_id
    ).first()

    if activity is None:
        raise HTTPException(
            status_code=404,
            detail="Activity not found"
        )

    db.delete(activity)
    db.commit()

    return {"message": "Activity deleted successfully"}
