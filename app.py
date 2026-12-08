from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from jobfeed.feed import load, search

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET"])

JOBS = load()

@app.get("/")
def home():
    return {"message":"Welcome to the Job Board"}

@app.get("/jobs")
def get_jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    res = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return sorted(res, key=lambda j: j.get("posted_on", ""), reverse=True)