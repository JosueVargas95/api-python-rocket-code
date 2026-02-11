from app.models.issue_model import Issues
from app.schemas.classify_issue_schema import ClassifyIssueResponse
from app.utils.dicctionary_tags import RULES

from fastapi import APIRouter, HTTPException

router: APIRouter = APIRouter()

@router.post("/classify-issue", response_model=ClassifyIssueResponse)
def classify_issues(issue: Issues) -> ClassifyIssueResponse:
    try:
        text = f"{issue.title} {issue.description}"
        tags = [tag for tag, pattern in RULES.items() if pattern.search(text)]
        return ClassifyIssueResponse(
            tags=tags
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
