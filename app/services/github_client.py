import httpx
from app.core.config import settings
from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)

class GitHubClient:
    def __init__(self):
        self.base_url = settings.GITHUB_API_BASE_URL
        self.headers = {
            "Accept": "application/vnd.github.v3+json"
        }
        if settings.GITHUB_PAT:
            self.headers["Authorization"] = f"Bearer {settings.GITHUB_PAT}"

    async def _request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.base_url}{endpoint}"
        async with httpx.AsyncClient() as client:
            try:
                response = await client.request(method, url, headers=self.headers, **kwargs)
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as e:
                logger.error(f"GitHub API Error: {e.response.status_code} - {e.response.text}")
                status_code = e.response.status_code
                detail = e.response.json().get("message", "GitHub API Error")
                raise HTTPException(status_code=status_code, detail=detail)
            except httpx.RequestError as e:
                logger.error(f"GitHub connection error: {str(e)}")
                raise HTTPException(status_code=500, detail="Error connecting to GitHub API")

    async def list_repositories(self):
        """Fetch repositories for the authenticated user."""
        if not settings.GITHUB_PAT:
            raise HTTPException(status_code=401, detail="GitHub PAT is completely missing, needed to fetch user's repos")
        return await self._request("GET", "/user/repos?sort=updated&per_page=10")

    async def list_issues(self, owner: str, repo: str):
        """List issues for a specific repository."""
        endpoint = f"/repos/{owner}/{repo}/issues"
        return await self._request("GET", endpoint)

    async def create_issue(self, owner: str, repo: str, title: str, body: str = None):
        """Create an issue in a specific repository."""
        endpoint = f"/repos/{owner}/{repo}/issues"
        payload = {"title": title}
        if body:
            payload["body"] = body
        return await self._request("POST", endpoint, json=payload)
