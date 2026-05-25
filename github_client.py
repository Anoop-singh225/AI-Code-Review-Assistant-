import requests
import os
from github import Github

def get_pr_diff(repo_full_name, pr_number):
    """Fetches the raw Git diff of a Pull Request."""
    token = os.getenv("GITHUB_TOKEN")
    url = f"https://api.github.com/repos/{repo_full_name}/pulls/{pr_number}"
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github.v3.diff"  # This header requests the diff format!
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.text
    return ""

def post_pr_comment(repo_full_name, pr_number, body):
    """Posts a comment on the Pull Request."""
    token = os.getenv("GITHUB_TOKEN")
    g = Github(token)
    repo = g.get_repo(repo_full_name)
    pr = repo.get_pull(pr_number)
    pr.create_issue_comment(body)
