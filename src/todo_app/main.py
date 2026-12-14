from fastapi import FastAPI

app = FastAPI(title="Todo App")


@app.get("/health")
def health_check():
    return {"status": "ok"}
