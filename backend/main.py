from fastapi import FastAPI

app = FastAPI(title = "AI Job Agent")
@app.get("/")
def home():
    return {"message": "AI Job Agent API Running!"}

@app.get("/health")
def health():
    return {"status": "healthy"}  

jobs = []

#Create a new job
@app.post("/jobs")
def create_job(job: dict):
    jobs.append(job)
    return {"message": "Job created successfully", "job": job}

#Get all jobs
@app.get("/jobs")
def get_jobs():
    return {"jobs": jobs}   