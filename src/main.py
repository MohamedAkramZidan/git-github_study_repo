from fastapi import FastAPI

app = FastAPI(title="ci pipline")


@app.get("/")
def home():
    return {"massage": "Valar morghulis"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
