# 📧 MailMonitor AI

**AI-powered Gmail monitoring and job application tracking system.**

MailMonitor AI is a Python-based application that monitors Gmail for job and internship-related emails, uses Google's Gemini AI to classify them, and provides a dashboard to track opportunities and applications.

## ✨ Features

- **Gmail Integration:** Fetches recent job and internship-related emails using Gmail API.
- **AI Email Classification:** Classifies emails into Internship, Job, Interview, Selection, Rejection, and Other.
- **Information Extraction:** Identifies company, role, deadline, summary, and priority.
- **Priority Alerts:** Highlights high-priority emails.
- **Application Tracker:** Add applications and manage their status.
- **Search and Filters:** Find emails by company, role, subject, or category.
- **Automatic Sync:** Refreshes and checks for new emails periodically.
- **Local Database:** Stores email records and application details using SQLite.
## 📸 Dashboard Screenshots

### Dashboard Overview
![Dashboard Overview](dashboard-overview.png)

### Priority Alerts
![Priority Alerts](priority-alerts.png)

### Application Tracker
![Application Tracker](application-tracker.png)

### Email Statistics
![Email Statistics](email-statistics.png)

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Gmail API
- SQLite
- Pandas
- Plotly

## 📂 Project Structure

```text
MailMonitor-AI/
│
├── app.py
├── gmail_service.py
├── ai_classifier.py
├── database.py
├── requirements.txt
├── test_ai.py
├── test_database.py
├── test_gmail.py
├── dashboard-overview.png
├── priority-alerts.png
├── application-tracker.png
├── email-statistics.png
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/abhishekchormale2303/MailMonitor-AI.git
cd MailMonitor-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

**Windows PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt (CMD):**
```cmd
venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure API credentials

- Create a Google Gemini API key.
- Enable the Gmail API in Google Cloud Console.
- Create OAuth 2.0 Desktop App credentials and download the credentials file as `credentials.json`.
- Place `credentials.json` in the root project folder, alongside `app.py`.
- Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Keep your API key, `credentials.json`, and `token.json` private. Never upload them to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

## 🔐 Privacy and Security

- Uses Gmail read-only access.
- Does not send, delete, or modify emails.
- Uses SQLite for local data storage.
- Email subject and snippet are sent to Gemini for AI classification.
- API keys and authentication files should remain private.
- Gmail data and application records are stored locally in the project's SQLite database.

## 🚀 Future Improvements

- Enhanced dashboard visualizations.
- Advanced email analytics.
- Improved job application insights.
- Deployment for online access.

## 👨‍💻 Developer

**Abhishek Chormale**

B.Tech Computer Science and Engineering

[GitHub Repository](https://github.com/abhishekchormale2303/MailMonitor-AI)

---

*Built with Python, Streamlit, Gmail API, and Google Gemini AI.*
