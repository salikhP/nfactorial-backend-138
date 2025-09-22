from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from api import router
from core.config import settings
from core.models import db_helper

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    print("Приложение запускается...")
    yield
    # Shutdown code
    print("Приложение завершается...")
    print("Engine successfully disposed")
    await db_helper.dispose()


app = FastAPI(
    lifespan=lifespan
)

app.include_router(router, prefix=settings.api.prefix)

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.runtime.host,
        port=settings.runtime.port,
        reload=True
    )
