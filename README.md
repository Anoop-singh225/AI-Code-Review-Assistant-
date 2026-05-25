# 🚀 AI-Powered Automated Code Review Assistant

An intelligent, fully automated Code Review Assistant built with **FastAPI**, **GitHub Webhooks**, and the **Groq Llama 3.1 API**. This tool acts as an automated Senior Developer that instantly analyzes Pull Requests, detects bugs, security vulnerabilities, and suggests optimized code snippets in real-time.

## ✨ Features
- **Instant Code Reviews:** Automatically triggers when a Pull Request is opened or synchronized.
- **AI Analysis:** Uses ultra-fast Groq (Llama 3.1-8b-instant) to read the code diffs.
- **Smart Feedback:** Detects syntax errors, security vulnerabilities (like `eval()`), and bad practices.
- **GitHub Integration:** Automatically posts a beautifully formatted Markdown comment directly on the PR with the AI's feedback.
- **FastAPI Backend:** Lightweight, asynchronous, and incredibly fast webhook handler.

## 🛠 Tech Stack
- **Python 3.x**
- **FastAPI** & **Uvicorn**
- **GitHub API** (PyGithub)
- **Groq API** (LLM Provider)

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Variables
Create a `.env` file in the root directory and add your secret keys:
```env
GITHUB_TOKEN=your_github_personal_access_token
GITHUB_WEBHOOK_SECRET=your_custom_webhook_secret_string
GROQ_API_KEY=your_groq_api_key
```
*(**Note:** Never commit the `.env` file to version control!)*

---

## 🚀 Running the Application

### Step 1: Start the FastAPI Server
Run the backend server locally on port 5000:
```bash
uvicorn main:app --reload --port 5000
```

### Step 2: Expose Localhost (ngrok)
Since GitHub needs a public URL to send webhooks, expose your local server using ngrok:
```bash
ngrok http 5000
```
Copy the generated `https` Forwarding URL.

### Step 3: Configure GitHub Webhook
1. Go to your GitHub Repository -> **Settings** -> **Webhooks** -> **Add webhook**.
2. **Payload URL**: Paste your ngrok URL and append `/webhook` (e.g., `https://<ngrok-id>.ngrok-free.app/webhook`).
3. **Content type**: Select `application/json`.
4. **Secret**: Enter the exact string you used for `GITHUB_WEBHOOK_SECRET` in your `.env`.
5. **Which events**: Select "Let me select individual events" and check **Pull requests**.
6. Save the webhook.

---

## 🎯 Usage
Create a new branch, add some code with an intentional bug, commit, and open a **Pull Request**. Within seconds, you will see an automated comment on your PR from the AI containing a detailed code review!

## 🤝 Contributing
Contributions are welcome! Feel free to open an issue or submit a pull request.

## 📝 License
This project is licensed under the MIT License.
