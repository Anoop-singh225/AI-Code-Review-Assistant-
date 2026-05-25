import os
import random
from github import Github
from dotenv import load_dotenv

load_dotenv()

def automate_pr():
    print("🚀 Starting Automatic PR Creation...")
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        print("❌ Error: GITHUB_TOKEN not found.")
        return

    g = Github(token)
    repo = g.get_repo("Anoop-singh225/Nirvana-Browser")
    
    # 1. Get main branch reference
    main_ref = repo.get_git_ref("heads/main")
    
    # 2. Create new branch
    branch_name = f"ai-automation-test-{random.randint(1000, 9999)}"
    print(f"🌿 Creating new branch: {branch_name}")
    repo.create_git_ref(ref=f"refs/heads/{branch_name}", sha=main_ref.object.sha)
    
    # 3. Create a bad python file to test the AI
    file_path = f"test_automation_{random.randint(10, 99)}.py"
    bad_code = '''
# This is a test file for the AI Reviewer
def fetch_data():
    api_key = "sk_live_1234567890abcdef" # Security Vulnerability
    url = "http://example.com" # Not HTTPS
    print("Fetching data...")
    for i in range(1000000): # Performance Bottleneck
        pass
    return True
'''
    
    print(f"📝 Creating test file: {file_path}")
    repo.create_file(
        path=file_path,
        message="Add automated test file for AI review",
        content=bad_code,
        branch=branch_name
    )
    
    # 4. Open Pull Request
    print("🔄 Opening Pull Request...")
    pr = repo.create_pull(
        title=f"Automated AI Test PR ({branch_name})",
        body="This PR was generated completely automatically by the AI assistant to test the Webhook!",
        head=branch_name,
        base="main"
    )
    
    print(f"✅ SUCCESS! PR Created Automatically.")
    print(f"👉 View PR here: {pr.html_url}")
    print("⏳ Wait 5-10 seconds, and the AI will post its review on this link!")

if __name__ == "__main__":
    automate_pr()
