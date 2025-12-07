# 🧠 Genbot – AI Chatbot with Secure On-Demand PDF Generator

Genbot is a lightweight AI chatbot built with **FastAPI**, **Ollama**, and **LaTeX (pdflatex)**.  
It provides normal chat responses and also generates **secure, formatted PDFs** on request.

PDFs are served from a **separate server (port 9000)** to prevent directory exposure.

---

## 📁 Project Structure

project/
│
├── server.py # Main backend (chat + PDF generator)
├── docs_server.py # Separate server serving PDFs only
├── index.html # Frontend UI (kept outside static directory)
│
└── docs/ # Generated PDFs (UUID filenames)
└── <file>.pdf



---

## 🚀 Requirements

### Install:
- Python 3.10+
- MiKTeX (Windows) / TeXLive (Linux/Mac)
- Ollama
- pdflatex must work:

pdflatex --version


### Install Python libs:

pip install fastapi uvicorn pydantic



### Pull the LLM:

ollama pull llama3.2:3b



---

## ⚙️ Running the System

### Start main server:

uvicorn server:app --host 0.0.0.0 --port 8000


### Start docs server:

python docs_server.py


---

## 💬 Using the Chatbot

Open:

index.html


### Normal chat:

hello

### PDF generation:

generate a pdf and write something about ai in it


You receive a link like:

http://localhost:9000/2af5e3cd-7322-4f3d-a21e-92bb8c9ec0ab.pdf



---

## 📸 Screenshots

Below are sample placeholder sections that you can replace with actual images.

### 1. Chat Interface  
*(Insert screenshot of chatting normally)*  
![Screenshot](https://cloudfilex3.s3.ap-southeast-2.amazonaws.com/DocgenPSS/ss1.png)


### 2. PDF Generation Response  
*(Screenshot showing the PDF download link in the chat)*  
![Screenshot](https://cloudfilex3.s3.ap-southeast-2.amazonaws.com/DocgenPSS/ss2.png)



### 3. Generated PDF  
*(Screenshot preview of the final PDF)*  
![Screenshot](https://cloudfilex3.s3.ap-southeast-2.amazonaws.com/DocgenPSS/ss3.png)




---

## 🔐 Security Notes

- `/docs` is **not** exposed via main API.
- PDFs served only through `docs_server.py`.
- All temp LaTeX files are deleted:
  - temp.tex  
  - temp.log  
  - temp.aux  
  - temp.pdf  

Only final PDFs remain.

---

## 🌍 Cloudflare Tunneling (Optional)

### Tunnel Chat Server (public):

cloudflared tunnel --url http://localhost:8000



### Tunnel Docs Server (separate):

cloudflared tunnel --url http://localhost:9000


Update `index.html`:

```js
fetch("https://your-chat-tunnel-url/chat")
PDF downloads will be from:

https://your-docs-tunnel-url/<uuid>.pdf
🧪 Troubleshooting
“Unable to reach backend”
Check server.py running on port 8000

Check docs_server.py running on port 9000

“pdflatex not found”
Install MiKTeX/TeXLive

Enable “install missing packages automatically”

Phone cannot open PDF
Use cloudflared tunnels (localhost not accessible externally)

🎯 What Genbot Currently Does
✔ AI chatbot
✔ Detects PDF-generation prompts
✔ Formats + boldens headings
✔ Creates LaTeX PDF cleanly
✔ Deletes temp build files
✔ Stores result in /docs
✔ PDF hosted separately on port 9000
✔ Fully cloudflare-tunnel compatible

