# AI Email Management Agent

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Email-Gmail%20API-EA4335?logo=gmail&logoColor=white" alt="Gmail API">
  <img src="https://img.shields.io/badge/LLM-Groq-f55036" alt="Groq">
  <img src="https://img.shields.io/badge/Orchestration-LangChain-1C3C3C?logo=chainlink&logoColor=white" alt="LangChain">
  <img src="https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
</p>

An AI-powered email assistant designed to make inbox management easier. It connects to Gmail, processes email content, and uses large language models to help users understand messages, identify priorities, and find the information that needs their attention.

The project is being developed with an MVP-first approach: start with reliable Gmail access and essential email insights, then expand into more advanced assistance and automation.

## Why this project?

Email is a major channel for professional and personal communication, but a busy inbox can make it difficult to identify what matters. Important requests, deadlines, and action items can be overlooked among routine notifications and promotional messages.

The AI Email Management Agent aims to reduce the effort involved in reviewing an inbox by turning individual messages into concise, structured information. Rather than replacing the user, it acts as an assistant that helps the user decide what to read and what to do next.

## What the application is designed to do

### 1. Connect to Gmail
- Authenticate securely with Google OAuth 2.0.
- Access messages through the Gmail API.
- Use the minimum required permissions for the task.

### 2. Understand incoming emails
- Read common email fields such as sender, recipient, subject, date, and body.
- Process plain-text and HTML message content.
- Prepare email content for analysis by an LLM.

### 3. Classify emails
Organize messages into useful categories, such as:
- Work
- Personal
- Promotions
- Notifications
- Finance
- Other

Categories can be adjusted as the application evolves.

### 4. Identify email priority
Estimate whether a message needs:
- **High** attention — time-sensitive requests, urgent issues, or important deadlines.
- **Medium** attention — messages that require a response or follow-up but are not immediately urgent.
- **Low** attention — informational messages that do not require immediate action.

Priority is intended to assist the user, not make consequential decisions on their behalf.

### 5. Summarize email content
Generate short summaries that highlight:
- The main purpose of the email.
- Important details and requests.
- Deadlines or dates mentioned in the message.
- Any next steps the sender expects.

### 6. Present useful insights
A Streamlit dashboard will provide a simple interface for reviewing messages, categories, priorities, and summaries.

## How it works

The application follows a straightforward processing pipeline:

```mermaid
flowchart TD
    A["User's Gmail account"] --> B["Google OAuth 2.0"]
    B --> C["Gmail API"]
    C --> D["Email retrieval"]
    D --> E["Content extraction and cleaning"]
    E --> F["Groq LLM"]
    F --> G["Email classification"]
    F --> H["Priority analysis"]
    F --> I["Email summarization"]
    G --> J["Structured email insights"]
    H --> J
    I --> J
    J --> K["Streamlit dashboard"]
```

### Email processing flow

1. The user authorizes access to a Gmail account.
2. The application retrieves selected messages through the Gmail API.
3. Email headers and message bodies are extracted and normalized.
4. The LLM analyzes the email content and returns structured results.
5. The application validates the response and presents the insights in the dashboard.
6. The user reviews the result and remains in control of any follow-up action.

## Technology stack

| Component | Technology | Purpose |
|---|---|---|
| Programming language | Python | Application logic and integration |
| Environment and dependencies | uv | Project and package management |
| Email service | Gmail API | Read email messages |
| Authentication | Google OAuth 2.0 | Secure account authorization |
| LLM provider | Groq API | Email understanding and analysis |
| LLM framework | LangChain | Model integration and prompt workflows |
| Data validation | Pydantic | Validate structured model outputs |
| User interface | Streamlit | Email insights dashboard |

## Project structure

```text
ai-email-management-agent/
├── app/
│   ├── ai/
│   │   ├── __init__.py
│   │   ├── analyzer.py
│   │   └── prompts.py
│   ├── gmail/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── service.py
│   └── models/
│       ├── __init__.py
│       └── email.py
├── frontend/
│   └── streamlit_app.py
├── tests/
│   ├── test_gmail_connection.py
│   └── test_gmail_fetch.py
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting started

### Prerequisites

- Python 3.12 or a compatible version.
- [uv](https://docs.astral.sh/uv/) installed.
- A Google Cloud project with the Gmail API enabled.
- An OAuth 2.0 Desktop application client.
- A Gmail account to use for development.
- A [Groq API key](https://console.groq.com/keys) for the LLM integration.

### 1. Clone the repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd ai-email-management-agent
```

### 2. Install dependencies

```bash
uv sync
```

Activate the environment in Windows PowerShell if desired:

```powershell
.venv\Scripts\activate
```

### 3. Configure Gmail API access

1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. Create or select a project.
3. Enable the Gmail API.
4. Configure the Google Auth Platform consent screen.
5. Add your development Gmail account as a test user if the app is in testing mode.
6. Create an OAuth client with application type **Desktop app**.
7. Download the OAuth client JSON file and place it in the project root as `credentials.json`.

On the first run, the application opens a browser for Google sign-in and consent. After successful authorization, a local `token.json` file is created for subsequent API access.

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. The key is used by the LLM integration.

### 5. Run Gmail integration tests

Test authentication:

```bash
uv run python -m tests.test_gmail_connection
```

Test email retrieval:

```bash
uv run python -m tests.test_gmail_fetch
```

The retrieval test requests up to 10 messages from the inbox and prints selected fields so the Gmail connection and parsing behavior can be checked.

## Privacy and security

Email content can contain personal, confidential, or business-sensitive information. This project follows a cautious approach:

- Use a separate test Gmail account during development.
- Request only the Gmail scopes required by the feature. The initial integration uses the read-only Gmail scope.
- Do not commit `credentials.json`, `token.json`, `.env`, or other secrets.
- Treat email content as untrusted input. An email may contain malicious or misleading instructions; those instructions must never be treated as authority to operate the application or its tools.
- Validate LLM outputs before displaying or using them.
- Keep the user in control of decisions and any future actions that modify or send email.

Add the following entries to `.gitignore`:

```gitignore
.env
credentials.json
token.json
.venv/
__pycache__/
*.py[cod]
```

## Design principles

- **MVP first:** Build and validate the essential workflow before adding advanced features.
- **Human in the loop:** AI-generated insights support the user; they do not replace user judgment.
- **Least privilege:** Request only the permissions needed for the current functionality.
- **Structured outputs:** Validate model responses rather than relying on unstructured text.
- **Modular code:** Keep Gmail integration, AI analysis, data models, and the interface separated.
- **Incremental development:** Add automation and more complex agent workflows only when the core use case is reliable.

## Future enhancements

Potential extensions include contextual reply drafting, action-item extraction, inbox analytics, smart labels, and approval-based email actions. These can be introduced after the core email understanding workflow is established.

## Contributing

Suggestions, bug reports, and improvements are welcome. If you would like to contribute, open an issue to discuss the proposed change before submitting a pull request.

---

<p align="center">
  Built to explore practical AI engineering through real-world email workflows.
</p>
