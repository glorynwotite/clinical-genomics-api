# Clinical Oncology & Genomic Data Integration Microservice (FastAPI / SQLAlchemy)

A high-throughput backend service engineered to unify heterogeneous clinical trial EDC data (RECIST 1.1 efficacy metrics, treatment regimens) with somatic variant NGS profiles.

## System Architecture

```text
  [ VCF Genomic Pipeline ]        [ EDC / Clinical Trial Records ]
             │                                   │
             └─────────────────┬─────────────────┘
                               ▼
            [ FastAPI Validation Layer (Pydantic V2) ]
                               │
                               ▼
              [ SQLite / SQLAlchemy ORM Database ]
             (Relational Patient-Variant Mapping)
                               │
                               ▼
              [ OpenAPI 3.0 / Swagger Interactive UI ]
   - GET  /patients/{patient_id}    -> Comprehensive Genomic Profile
   - POST /biomarkers/match         -> Cohort Discovery by Gene & VAF
   - POST /patients/{id}/variants   -> Somatic Variant Ingestion
```

## Key Capabilities
* **Clinical-Genomic Harmonization:** Structured relational models linking patient tumor classifications and RECIST outcomes directly to chromosomal coordinates and Variant Allele Frequencies (VAF).
* **Automated Data Validation:** Strict type safety and boundary enforcement using Pydantic V2 schemas.
* **Precision Cohort Matching:** Query endpoints for filtering target populations harboring actionable oncogenic drivers (e.g., EGFR T790M, BRAF V600E, KRAS G12D).
* **Automated Testing Suite:** End-to-end integration and API unit tests via Pytest and HTTPX.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Launch the Microservice
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Interactive API Documentation
Open your browser and navigate to:
```
http://localhost:8000/docs
```

### 4. Run Automated Test Suite
```bash
python3 -m pytest test_main.py -v
```
