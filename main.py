from fastapi import FastAPI, Request
from dotenv import load_dotenv
from github_client import get_pr_diff, post_pr_comment
from ai_reviewer import analyze_code_diff
import uvicorn
import os

load_dotenv()
app = FastAPI()

@app.post("/webhook")
async def github_webhook(request: Request):
    """Receives webhook payloads from GitHub."""
    payload = await request.json()
    
    # We only trigger the AI when a Pull Request is opened or new code is pushed (synchronized)
    action = payload.get("action")
    if "pull_request" in payload and action in ["opened", "synchronize"]:
        repo_full_name = payload["repository"]["full_name"]
        pr_number = payload["pull_request"]["number"]
        
        print(f"\\n[Webhook] Received for PR #{pr_number} in {repo_full_name} (Action: {action})")
        
        # 1. Fetch the actual code changes
        print("[Status] Fetching PR Diff...")
        diff_text = get_pr_diff(repo_full_name, pr_number)
        
        # 2. Send the code to AI for review
        print("[Status] AI is reviewing the code...")
        review_comment = analyze_code_diff(diff_text)
        
        # 3. Post the AI's review back to GitHub
        print("[Status] Posting review back to GitHub...")
        post_pr_comment(repo_full_name, pr_number, f"### AI Code Review Assistant\\n\\n{review_comment}")
        
        print("[Success] Review successfully posted!\\n")
        return {"status": "success", "message": "Review posted."}
        
    return {"status": "ignored", "message": "Not a relevant PR action."}

if __name__ == "__main__":
    print("🚀 Starting AI Code Reviewer Server...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
