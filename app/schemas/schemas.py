from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List

class VariantBase(BaseModel):
    gene: str
    chromosome: str
    position: int
    ref_allele: str
    alt_allele: str
    variant_allele_frequency: float = Field(..., ge=0.0, le=1.0)
    clinical_significance: str

class VariantCreate(VariantBase):
    pass

class VariantResponse(VariantBase):
    id: int
    patient_id: str

    model_config = ConfigDict(from_attributes=True)

class PatientBase(BaseModel):
    patient_id: str
    tumor_type: str
    treatment_arm: str
    recist_response: str

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int
    variants: List[VariantResponse] = []

    model_config = ConfigDict(from_attributes=True)

class BiomarkerMatchRequest(BaseModel):
    gene: str
    min_vaf: float = 0.05
