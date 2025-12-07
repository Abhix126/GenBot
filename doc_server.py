from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

DOCS_DIR = "docs"

app = FastAPI()
app.mount("/", StaticFiles(directory=DOCS_DIR, html=True), name="docs")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=9000)
