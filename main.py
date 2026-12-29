from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hello，姜奥赛"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/item/{name}")
def get_item(name: str):
    return {"item": name}


@app.get("/version")
def version():
    return {"version": "1.0.0", "author": "TeamMate"}


if __name__ == "__main__":
    uvicorn.run(app, reload=True)
