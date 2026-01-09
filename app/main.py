from fastapi import FastAPI

app = FastAPI(title="Portfolio Backend")

@app.get("/health")
def health():
    return {"status": "ok"}
