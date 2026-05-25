import os
from groq import Groq

def analyze_code_diff(diff_text):
    """Sends the Git diff to Groq Llama 3 for security and code review."""
    if not diff_text.strip():
        return "No code changes detected."

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    
    system_prompt = (
        "You are an expert Senior Security Engineer and Code Reviewer. "
        "Review the provided Git Diff. "
        "Identify potential bugs, security vulnerabilities (OWASP top 10), and performance bottlenecks. "
        "Provide a clear, friendly summary of your findings. Use markdown lists and code blocks where necessary. "
        "If the code looks perfect, say 'The code looks solid! No major issues found.' 🚀"
    )
    
    prompt = f"Please review this diff:\n\n{diff_text[:15000]}" # Limit to 15k chars to avoid token limits on huge PRs
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Updated to latest supported Groq model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error during AI Review: {str(e)}"
