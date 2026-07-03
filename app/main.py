from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.routers import retail
from database.db import close_pool, init_pool

load_dotenv()

print(os.getenv("LANGSMITH_API_KEY"))

@asynccontextmanager
async def lifespan(_: FastAPI):
    # Startup
    print("Initializing DB pool...")
    init_pool()
    print("DB pool initialized")

    yield

    # Shutdown
    print("Closing DB pool...")
    close_pool()
    print("DB pool closed")


app = FastAPI(lifespan=lifespan)


@app.get("/")
def read_root():
    return RedirectResponse("/docs")


@app.get("/healthcheck")
async def health_check():
    return {"status": "ok"}


app.include_router(retail.router, tags=["Retail"], prefix="/retail")
