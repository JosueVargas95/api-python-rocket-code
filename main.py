from app.routes.routes import router

from app.middlewares.auth_middleware import auth_api_key
from app.middlewares.secure_middleware import set_secure_headers
from app.middlewares.cors_middleware import setup_cors

from fastapi import FastAPI

app = FastAPI(title="Issue microservice")

# Middleware
app.middleware("http")(set_secure_headers)
setup_cors(app)
app.middleware("http")(auth_api_key)

# Routes
app.include_router(router, prefix="/api/v1", tags=["v1"])

@app.get("/")
def root():
    return {"message": "Issue API running 🚀"}
