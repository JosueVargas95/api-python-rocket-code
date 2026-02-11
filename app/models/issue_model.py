from pydantic import BaseModel

class Issues(BaseModel):
    title: str
    description: str
