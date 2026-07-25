from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware



app=FastAPI(title='F1 Analytics API', version='1.0.0', description=' Backend API for the F1 Analytics Dashboard')


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "status": "running",
        "project": "F1 Analytics Dashboard",
        "version": "1.0.0"
    }