from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

app = FastAPI(title="Autonomous Certification API")

# In-memory storage
certifications_db = {}

class Certification(BaseModel):
    name: str
    description: Optional[str] = None
    status: Optional[str] = "pending"

class CertificationResponse(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    status: str

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/certifications", response_model=CertificationResponse)
def create_certification(cert: Certification):
    cert_id = str(uuid.uuid4())[:8]
    certification = CertificationResponse(
        id=cert_id,
        name=cert.name,
        description=cert.description,
        status=cert.status or "pending"
    )
    certifications_db[cert_id] = certification
    return certification

@app.get("/certifications/{cert_id}", response_model=CertificationResponse)
def get_certification(cert_id: str):
    if cert_id not in certifications_db:
        raise HTTPException(status_code=404, detail="Certification not found")
    return certifications_db[cert_id]