from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello FastAPI + Git"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/item/{name}")
def get_item(name: str):
    return {"item": name}


if __name__ == "__main__":
    uvicorn.run(app, reload=True)
