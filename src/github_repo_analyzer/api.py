import requests
from requests.adapters import HTTPAdapter
from requests.exceptions import RequestException
from urllib3.util.retry import Retry
from typing import Any, Dict, List

BASE_URL = "https://api.github.com"

# Set up a session with retries
session = requests.Session()
retries = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retries))

def fetch_repo(repo: str) -> Dict[str, Any]:
    url = f"{BASE_URL}/repos/{repo}"
    try:
        response = session.get(url, timeout=15)
        response.raise_for_status()
        return response.json()
    except RequestException as e:
        raise RuntimeError(f"Network error fetching repo data: {e}") from e

def fetch_contributors(repo: str) -> List[Dict[str, Any]]:
    url = f"{BASE_URL}/repos/{repo}/contributors"
    try:
        response = session.get(url, timeout=15)
        response.raise_for_status()
        return response.json()
    except RequestException as e:
        raise RuntimeError(f"Network error fetching contributors: {e}") from e



