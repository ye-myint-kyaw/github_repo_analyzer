from typing import List
from github_repo_analyzer.models import Repository, Contributor
from github_repo_analyzer.api import fetch_repo, fetch_contributors

def get_repo_data(repo: str) -> Repository:
    repo_data = fetch_repo(repo)

    return Repository(
        name=repo_data["name"],
        stars=repo_data["stargazers_count"],
        forks=repo_data["forks_count"], 
        open_issues=repo_data["open_issues_count"]
    )

def get_top_contributors(repo: str, limit: int = 5) -> List[Contributor]:
    contributors_data = fetch_contributors(repo)

    top_contributors: List[Contributor] = []
    for contributor in contributors_data[:limit]:
        top_contributors.append(
            Contributor(
                username=contributor["login"],
                contributions=contributor["contributions"]
            )
        )
    return top_contributors;
    
