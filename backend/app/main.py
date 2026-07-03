from fastapi import FastAPI

app = FastAPI(
    title="AI Customer Support SaaS",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Backend is running successfully"
    }