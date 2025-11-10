import uvicorn
from fastapi import FastAPI

from api.exceptions import internal_error_handler
from api.routers.v1.incidents import router as incidents_router
from api.settings import get_settings

settings = get_settings()

app = FastAPI(title="Incident API", version="1.0.0")

app.include_router(incidents_router)
app.add_exception_handler(Exception, internal_error_handler)


if __name__ == "__main__":
    uvicorn.run(app, host=settings.app.host, port=settings.app.port)
