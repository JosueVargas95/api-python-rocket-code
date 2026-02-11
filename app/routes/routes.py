from app.routes import classify_issue_route

from fastapi import APIRouter

router: APIRouter = APIRouter()

router.include_router(classify_issue_route.router, prefix="/issues", tags=["Issues"])
