from fastapi import APIRouter, Depends, Query, Body
from typing import List
from app.services.github_client import GitHubClient
from app.schemas.github import Repository, Issue, IssueCreate

router = APIRouter()

def get_github_client():
    return GitHubClient()

@router.get("/repos", response_model=List[Repository])
async def list_repositories(client: GitHubClient = Depends(get_github_client)):
    """
    Fetch up to 10 recently updated repositories for the authenticated user.
    """
    repos = await client.list_repositories()
    return repos

@router.get("/list-issues", response_model=List[Issue])
async def list_issues(
    owner: str = Query(..., description="The organization or user name"),
    repo: str = Query(..., description="The repository name"),
    client: GitHubClient = Depends(get_github_client)
):
    """
    Fetch the issues from a specified repository.
    """
    issues = await client.list_issues(owner, repo)
    return issues

@router.post("/create-issue", response_model=Issue, status_code=201)
async def create_issue(
    owner: str = Query(..., description="The organization or user name"),
    repo: str = Query(..., description="The repository name"),
    issue_data: IssueCreate = Body(...),
    client: GitHubClient = Depends(get_github_client)
):
    """
    Create a new issue in a specified repository.
    """
    issue = await client.create_issue(
        owner=owner,
        repo=repo,
        title=issue_data.title,
        body=issue_data.body
    )
    return issue
