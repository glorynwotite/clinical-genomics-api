from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class PatientModel(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, unique=True, index=True, nullable=False)
    tumor_type = Column(String, nullable=False)
    treatment_arm = Column(String, nullable=False)
    recist_response = Column(String, nullable=False)

    variants = relationship("VariantModel", back_populates="patient", cascade="all, delete-orphan")

class VariantModel(Base):
    __tablename__ = "variants"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(String, ForeignKey("patients.patient_id"), nullable=False)
    gene = Column(String, index=True, nullable=False)
    chromosome = Column(String, nullable=False)
    position = Column(Integer, nullable=False)
    ref_allele = Column(String, nullable=False)
    alt_allele = Column(String, nullable=False)
    variant_allele_frequency = Column(Float, nullable=False)
    clinical_significance = Column(String, nullable=False)

    patient = relationship("PatientModel", back_populates="variants")
