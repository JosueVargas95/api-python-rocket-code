from app.config.config import settings

from fastapi import FastAPI, Request, Response
from starlette.middleware.base import RequestResponseEndpoint

app = FastAPI()

async def auth_api_key(request: Request, call_next: RequestResponseEndpoint):
    api_key = request.headers["x-api-key"]
    if (api_key != settings.api_key):
        print("Unauthorized: Invalid API Key")
        return Response(
            content="Unauthorized: Invalid API Key",
            status_code=401
        )

    return await call_next(request)
