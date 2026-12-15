from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return { "message": "Welcome to the FastAPI application!", "status": "healthy" }

# Instead of using terminal for running the application, you can use the command below to run it directly from this script.
# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)