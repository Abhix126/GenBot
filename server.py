import os
import subprocess
import uuid
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama

# --- Config ---
DOCS_DIR = "docs"
os.makedirs(DOCS_DIR, exist_ok=True)

FASTAPI_HOST = "http://localhost:9000"  # PDF file server

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Request Model ---
class Message(BaseModel):
    prompt: str

# --- Helpers ---
def get_unique_filename():
    return str(uuid.uuid4())

def is_pdf_request(text: str):
    keywords = ["generate pdf", "create pdf", "make pdf", "write pdf", "pdf please"]
    return any(k in text.lower() for k in keywords)

# --- Heading Cleaner ---
def clean_and_format_text(text: str):
    """
    Removes Markdown ** ** and auto-boldens headings.
    """
    cleaned = text.replace("**", "").strip()

    lines = cleaned.split("\n")
    final_lines = []

    for line in lines:
        stripped = line.strip()

        # Identify headings:
        # If the entire line is < 80 chars and contains no punctuation except space
        if stripped and (
            stripped.istitle() or                 # "Introduction"
            stripped.isupper() or                # "MECHANICAL ERA"
            (":" not in stripped and len(stripped.split()) <= 6)  # short phrase
        ):
            final_lines.append(f"\\textbf{{{stripped}}}\n")
        else:
            final_lines.append(stripped)

    return "\n".join(final_lines)


# --- Chat Endpoint ---
@app.post("/chat")
def chat(message: Message):
    user_prompt = message.prompt

    # --- PDF Mode ---
    if is_pdf_request(user_prompt):
        pdf_prompt = (
            "Return ONLY raw text content for a PDF. "
            "Do NOT use Markdown or **. "
            "Write clean plain text.\n\n"
            f"User request: {user_prompt}"
        )

        try:
            llm_response = ollama.chat(
                model="llama3.2:3b",
                messages=[{"role": "user", "content": pdf_prompt}]
            )
            pdf_raw_content = llm_response["message"]["content"]
        except Exception as e:
            return {"response": f"LLM Error: {str(e)}"}

        # --- CLEAN + BOLDEN HEADINGS ---
        pdf_content = clean_and_format_text(pdf_raw_content)

        # --- Build LaTeX ---
        latex_code = r"""
\documentclass[12pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}

\begin{document}
""" + pdf_content + r"""

\end{document}
"""

        # --- Paths ---
        pdf_filename = get_unique_filename() + ".pdf"
        temp_tex_path = os.path.join(DOCS_DIR, "temp.tex")
        final_pdf_path = os.path.join(DOCS_DIR, pdf_filename)

        with open(temp_tex_path, "w", encoding="utf-8") as f:
            f.write(latex_code)

        # --- Compile ---
        try:
            subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "temp.tex"],
                cwd=DOCS_DIR,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=True
            )

            # Move final PDF
            temp_pdf_path = os.path.join(DOCS_DIR, "temp.pdf")
            if os.path.exists(temp_pdf_path):
                os.replace(temp_pdf_path, final_pdf_path)

            # Cleanup
            for ext in [".aux", ".log", ".tex"]:
                p = os.path.join(DOCS_DIR, "temp" + ext)
                if os.path.exists(p):
                    os.remove(p)

            link = f'<a href="{FASTAPI_HOST}/{pdf_filename}" target="_blank">PDF ready!📝Click to download</a>'
            return {"response": link}

        except Exception as e:
            return {"response": f"LaTeX compilation failed:\n{str(e)}"}

    # --- Normal Chat Mode ---
    try:
        res = ollama.chat(
            model="llama3.2:3b",
            messages=[{"role": "user", "content": user_prompt}]
        )
        return {"response": res["message"]["content"]}
    except Exception as e:
        return {"response": f"LLM Error: {str(e)}"}
