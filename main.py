from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, EmailStr
from typing import Optional
from enum import Enum

app = FastAPI(title="Candidate Management API")

# --- Enums & Models ---

class Status(str, Enum):
    applied   = "applied"
    interview = "interview"
    selected  = "selected"
    rejected  = "rejected"

class CandidateIn(BaseModel):
    name:   str
    email:  EmailStr
    skill:  str
    status: Status = Status.applied

class StatusUpdate(BaseModel):
    status: Status

class CandidateOut(CandidateIn):
    id: int

# --- In-memory store ---

db: dict[int, CandidateOut] = {}
counter = 0

# --- Routes ---

@app.post("/candidates", response_model=CandidateOut, status_code=201)
def create_candidate(candidate: CandidateIn):
    global counter
    counter += 1
    record = CandidateOut(id=counter, **candidate.model_dump())
    db[counter] = record
    return record


@app.get("/candidates", response_model=list[CandidateOut])
def get_candidates(status: Optional[Status] = Query(default=None)):
    candidates = list(db.values())
    if status:
        candidates = [c for c in candidates if c.status == status]
    return candidates


@app.put("/candidates/{id}/status", response_model=CandidateOut)
def update_status(id: int, update: StatusUpdate):
    if id not in db:
        raise HTTPException(status_code=404, detail="Candidate not found")
    db[id].status = update.status
    return db[id]