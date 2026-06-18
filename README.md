# Artificial Intelligence Operations (AI-Ops)

A sleek, asynchronous custom terminal interface powered by FastAPI and integrated with the Google Gemini 2.5 Flash engine. This project serves as an elite AI operational terminal dashboard, using dynamic system instructions to drive highly analytical, accurate, and technical interactions.

---

## 🖥️ System Preview

https://github.com/user-attachments/assets/0f093d56-1668-44fd-ac46-da16478ec640

> **System Status:** OPERATIONAL
> *Core dashboard showing off the interactive terminal layout, custom cyberpunk style configurations, and asynchronous message delivery.*

---

## 🛠️ Core Architecture & Features

- **FastAPI Core Engine:** High-performance, asynchronous Python web framework optimized for swift JSON payload transfers.
- **Gemini 2.5 Flash Integration:** Secure native API hooks streaming instructions to an elite assistant persona ("Core").
- **Robust Configuration Mapping:** Completely decoupled credential handling using `python-dotenv` architectures to protect infrastructure variables.
- **Minimalist Frontend Layout:** Zero-dependency file streaming delivering a clean, tactical terminal user interface.

### Project Blueprint
```text
.
├── .env.example        # Clear template for infrastructure variables
├── .gitignore          # Rigid Git filters to isolate dependencies and keys
├── README.md           # System documentation and execution blueprints
├── requirements.txt    # Managed production package dependencies
└── src/
    ├── __init__.py     # Python package initializing agent
    ├── config.py       # Cryptographic environment configuration parser
    └── app/
        ├── main.py     # Central FastAPI router and backend engine
        └── templates/
            └── index.html # Custom terminal frontend workspace
```

### 🚀 Deployment & Installation

*1. Clone & Initialize Environment*
Clone the repository and cross-verify your environment directory:

```
git clone https://github.com/Friendly-user0/Artificial-Intelligence-Operations.git

cd Artificial-Intelligence-Operations
```

*2. Activate Virtual Environment & Install Modules*
Spin up your isolated python runtime environment and deploy necessary dependencies:

```
source venv/bin/activate
```
```
pip install -r requirements.txt
```

*3. Establish Infrastructure Configurations*
Generate your local configuration sheet from the tracking template:
```
cp .env.example .env
```
Open the newly created .env file and insert your dedicated Google Gemini API credential:

```
GEMINI_API_KEY="AQ.Ab8RN6YourSecretKeyHere"
HOST="127.0.0.1"
PORT=8000
```

*4. Execute the Application*
Launch the backend framework engine using Uvicorn:

```
uvicorn src.app.main:app --reload
```

- Once initialized, direct your desktop browser routing module to:
👉 http://127.0.0.1:8000

### Conversation

<img width="812" height="482" alt="firstAIproject" src="https://github.com/user-attachments/assets/801bddb9-2f8f-428c-b913-c32383700d2e" />
