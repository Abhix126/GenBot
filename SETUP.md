# Project Setup Guide

This document provides step-by-step instructions to set up the Genbot project locally. It includes installation of dependencies, project directory structure, and how to start the application.

---

## 1. Prerequisites

Before starting, make sure you have the following installed on your system:

- **Python 3.11+**
  - Check installation:  
    ```bash
    python --version
    ```
- **pip** (Python package installer)
  - Check installation:  
    ```bash
    pip --version
    ```
- **pdflatex / LaTeX distribution**
  - Windows: Install **MiKTeX**  
    [https://miktex.org/download](https://miktex.org/download)  
  - Linux: Install TeX Live  
    ```bash
    sudo apt install texlive-latex-base
    ```
  - Mac: Install MacTeX  
    [https://www.tug.org/mactex/](https://www.tug.org/mactex/)
- **Node.js** (optional if using local web UI live server)  
  - Check installation:  
    ```bash
    node --version
    ```

---

## 2. Clone or Create Project Directory

Create a new project folder or clone your repository:

```bash
mkdir genbot-project
cd genbot-project
Your project directory should have the following structure:

genbot-project/
│
├── server.py            # FastAPI backend server
├── index.html           # Frontend UI
├── docs/                # Generated PDFs will be stored here
└── README.md
server.py → FastAPI backend handles chat and PDF generation.

index.html → Frontend UI for chatting and PDF requests.

docs/ → Folder where generated PDFs are stored.

Create the docs folder:
mkdir docs
3. Create Python Virtual Environment (Optional but Recommended)
python -m venv venv
Activate the virtual environment:

Windows:

venv\Scripts\activate
Linux/Mac:

source venv/bin/activate
4. Install Required Python Dependencies
Install FastAPI, Uvicorn, and Ollama Python SDK:

pip install fastapi uvicorn ollama
Make sure ollama is installed and configured correctly for your LLM.

5. Configure Server.py
Ensure the following in server.py:

Correct path to docs folder:

DOCS_DIR = "docs"
Set FastAPI host URL (used in frontend link generation):


FASTAPI_HOST = "http://localhost:8000"
6. Start the Backend Server
Run FastAPI using Uvicorn:


uvicorn server:app --host 0.0.0.0 --port 8000 --reload
--reload → Automatically reloads server on code changes.

Server will run at:


http://localhost:8000
7. Open Frontend UI
Open index.html in your browser.

If using a local live server (VSCode Live Server or http-server), make sure the URL for backend in JS matches your server:

javascript

fetch("http://localhost:8000/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt: text })
})
8. Test Chat and PDF Generation
Type a prompt in the chatbox.

For PDF generation, use prompts like:


Generate a PDF about the evolution of computers.
PDF link will appear in the chat.

Generated PDFs are saved in docs/.

9. Optional: Serve Docs Folder Separately (Secure Access)
Start another FastAPI or simple HTTP server for docs:


uvicorn docs_server:app --host 0.0.0.0 --port 9000
Replace URLs in frontend to:

javascript

<a href="http://localhost:9000/<pdf_filename>" target="_blank">Download PDF</a>
This isolates PDF access and can be tunneled separately.

10. Optional: Tunneling for Public Access
Use Cloudflared or Ngrok to expose backend and/or docs folder:

Cloudflared example:


cloudflared tunnel --url http://localhost:8000
cloudflared tunnel --url http://localhost:9000
Replace URLs in index.html with the generated public URL.

11. Cleaning Up
Temporary files (temp.tex, temp.aux, temp.pdf) are automatically removed after compilation.

PDFs remain in docs/ until manually deleted or cleaned up.

12. Notes
Headings in generated PDFs are boldened.

No unnecessary characters like ** appear.

The frontend supports clickable PDF links.

