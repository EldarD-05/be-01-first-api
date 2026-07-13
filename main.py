from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello from my first API"}

@app.get("/status")
def status():
    return {"status": "ok", "week": 1, "track": "Backend AI Engineering"}