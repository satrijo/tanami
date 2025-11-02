from fastapi import FastAPI
app = FastAPI()

@app.get("/api/v1/hello")
def read_root():
    return {"message": "Hello from Tanami API (Conda 3.10 di template baru)!"}