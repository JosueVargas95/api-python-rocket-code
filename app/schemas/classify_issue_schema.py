from pydantic import BaseModel
from typing import List

class ClassifyIssueResponse(BaseModel):
    tags: List[str]