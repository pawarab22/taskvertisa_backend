from pydantic import BaseModel
from typing import List, Optional

class Repository(BaseModel):
    id: int
    name: str
    full_name: str
    html_url: str
    description: Optional[str] = None

class IssueCreate(BaseModel):
    title: str
    body: Optional[str] = None

class Issue(BaseModel):
    id: int
    number: int
    title: str
    html_url: str
    state: str
