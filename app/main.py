from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator


app = FastAPI(
    title="Secure API Platform",
    version="1.0"
)


Instrumentator().instrument(app).expose(app)


@app.get("/")
def root():
    return {
        "message": "Secure API Platform running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }