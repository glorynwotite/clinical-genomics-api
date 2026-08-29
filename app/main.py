from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from contextlib import asynccontextmanager

from app.core.database import init_db, get_db
from app.models.models import PatientModel, VariantModel
from app.schemas.schemas import (
    PatientCreate, PatientResponse,
    VariantCreate, VariantResponse,
    BiomarkerMatchRequest
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="Clinical & Genomic Data Integration Microservice",
    description="REST API bridging clinical trial RECIST outcomes with somatic variant genomic profiles.",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "clinical-genomics-api"}

@app.post("/patients", response_model=PatientResponse)
def create_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    db_patient = db.query(PatientModel).filter(PatientModel.patient_id == patient.patient_id).first()
    if db_patient:
        raise HTTPException(status_code=400, detail="Patient already registered")
    
    new_patient = PatientModel(**patient.model_dump())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    return new_patient

@app.post("/patients/{patient_id}/variants", response_model=VariantResponse)
def add_variant_to_patient(patient_id: str, variant: VariantCreate, db: Session = Depends(get_db)):
    db_patient = db.query(PatientModel).filter(PatientModel.patient_id == patient_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    new_variant = VariantModel(patient_id=patient_id, **variant.model_dump())
    db.add(new_variant)
    db.commit()
    db.refresh(new_variant)
    return new_variant

@app.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient_genomic_profile(patient_id: str, db: Session = Depends(get_db)):
    db_patient = db.query(PatientModel).filter(PatientModel.patient_id == patient_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return db_patient

@app.post("/biomarkers/match", response_model=List[PatientResponse])
def match_patients_by_biomarker(query: BiomarkerMatchRequest, db: Session = Depends(get_db)):
    matched_variants = db.query(VariantModel).filter(
        VariantModel.gene == query.gene.upper(),
        VariantModel.variant_allele_frequency >= query.min_vaf
    ).all()
    
    patient_ids = list({v.patient_id for v in matched_variants})
    return db.query(PatientModel).filter(PatientModel.patient_id.in_(patient_ids)).all()
