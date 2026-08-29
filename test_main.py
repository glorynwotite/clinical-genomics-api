from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "clinical-genomics-api"}

def test_get_patient_profile():
    response = client.get("/patients/ONC-001")
    assert response.status_code == 200
    data = response.json()
    assert data["patient_id"] == "ONC-001"
    assert len(data["variants"]) >= 1

def test_biomarker_matching():
    payload = {"gene": "EGFR", "min_vaf": 0.10}
    response = client.post("/biomarkers/match", json=payload)
    assert response.status_code == 200
    patients = response.json()
    assert len(patients) >= 1
    assert any(p["patient_id"] == "ONC-001" for p in patients)
