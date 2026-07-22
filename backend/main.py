from fastapi import FastAPI

app = FastAPI(title = "AI Job Agent")
@app.get("/")
def home():
    return {"message": "AI Job Agent API Running!"}