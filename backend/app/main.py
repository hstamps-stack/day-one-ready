from fastapi import FastAPI

app = FastAPI(title="Day-one Ready")


@app.get("/health")
def health():
    return {"status": "ok"}

