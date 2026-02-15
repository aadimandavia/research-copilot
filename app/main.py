from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def home():
    return{"message":"Research copilot Backend is running"}