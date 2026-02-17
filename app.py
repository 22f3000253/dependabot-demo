from fastapi import FastAPI
import requests
import pandas as pd
import numpy as np
from dotenv import load_dotenv

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Dependabot Demo API"}

@app.get("/version")
def get_versions():
    return {
        "fastapi": "0.104.1",
        "requests": requests.__version__,
        "pandas": pd.__version__,
        "numpy": np.__version__
    }

if __name__ == "__main__":
    print("Dependencies loaded successfully!")
    print(f"FastAPI app ready")
