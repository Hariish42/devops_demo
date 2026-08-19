from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello from DevOps CI/CD"}


@app.get("/health")
def health():
    return {"status": "healthy"}
