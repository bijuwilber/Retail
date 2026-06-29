from dotenv import load_dotenv
load_dotenv()
import os

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.routers import retail, vectors

import os

print(os.getenv("LANGSMITH_API_KEY"))
app = FastAPI()


@app.get("/")
def read_root():
    return RedirectResponse("/docs")


@app.get("/healthcheck")
async def health_check():
    return {"status": "ok"}


app.include_router(retail.router, tags=["Retail"], prefix="/retail")
