import argparse
from github_repo_analyzer.services import get_repo_data, get_top_contributors

def main() -> None:
    parser = argparse.ArgumentParser(
        description="GitHub Repo Activity Analyzer"
    )
    parser.add_argument(
        "--repo",
        required=True,
        help="Repository in owner/repo format"
    )

    args = parser.parse_args()

    repo = get_repo_data(args.repo)
    contributors = get_top_contributors(args.repo)

    print(f"\nRepository: {repo.name}")
    print(f"Stars: {repo.stars}")
    print(f"Forks: {repo.forks}")
    print(f"Open Issues: {repo.open_issues}\n")

    print("Top Contributors:")
    for contributor in contributors:
        print(f"- {contributor.username}: {contributor.contributions} contributions")

if __name__ == "__main__":
    main()