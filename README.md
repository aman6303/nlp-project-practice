# nlp-project-practice

A multi-interface Natural Language Processing (NLP) application built around a shared core service layer (`src/nlp_project_practice`) and exposed through **three distinct user interfaces**:

1. **CLI** — Interactive terminal application (`interfaces/cli.py`)
2. **Desktop GUI** — Tkinter desktop application (`interfaces/gui.py`)
3. **Web App** — Flask web application (`interfaces/web.py`)

All three interfaces share the same authentication, JSON user database, and local Hugging Face Transformer pipelines.

---

## Demo Screenshots

### Command Line Interface (CLI)
![CLI Demo](assets/cli_demo.png)

### Desktop GUI (Tkinter)
![GUI Demo](assets/gui_demo.png)

### Web Application (Flask)
![Web Demo](assets/web_demo.png)

---

## Application Flow

1. **Launch (Home / Auth):**
   - **Register** a new user (`name`, `email`, `password`) stored in `db.json`
   - **Login** with existing credentials
   - **Exit** (CLI / GUI) or **Logout** (Web session cleared via `/logout`)
2. **Post-Login (User Menu / Profile):**
   - **Named Entity Recognition (NER)**
   - **Sentiment Analysis**
   - **Language Detection**
   - **Logout**
3. **Processing:**
   - The chosen interface collects text input from the user and passes it to `NLPOperations` (`src/nlp_project_practice/nlp_services.py`).
   - Inference runs locally using pre-trained Hugging Face `transformers` pipelines, returning structured Python dictionaries/lists rendered back to the user.

---

## Models & Usage Info

All NLP tasks run locally via `transformers.pipeline` in [`src/nlp_project_practice/nlp_services.py`](src/nlp_project_practice/nlp_services.py):

| Task | Model ID | Pipeline & Settings | Input | Output Format |
| :--- | :--- | :--- | :--- | :--- |
| **Named Entity Recognition (NER)** | [`dslim/bert-base-NER`](https://huggingface.co/dslim/bert-base-NER) | `pipeline("ner", aggregation_strategy="simple")` | Text / paragraph (`str`) | `[{"entity": "...", "type": "PER \| ORG \| LOC \| MISC", "score": 0.9572}, ...]` |
| **Sentiment Analysis** | [`cardiffnlp/twitter-roberta-base-sentiment-latest`](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest) | `pipeline("text-classification", truncation=True, max_length=512)` | Text (`str`) | `{"label": "positive \| neutral \| negative", "score": 0.54}` |
| **Language Detection** | [`papluca/xlm-roberta-base-language-detection`](https://huggingface.co/papluca/xlm-roberta-base-language-detection) | `pipeline("text-classification", truncation=True, max_length=512)` | Text (`str`) | `{"language": "en", "score": 0.8968}` |

> **Note:** On the first run with internet access, `transformers` downloads model weights into the local Hugging Face cache (`~/.cache/huggingface`). Subsequent runs work offline once cached, though loading all three models at startup takes several seconds.

---

## Storage Summary

Measured disk usage on the current setup:

### 1. Models Cache (`~/.cache/huggingface`) — **~2.4 GB total**
| Component | Disk Size | Notes |
| :--- | :---: | :--- |
| `dslim/bert-base-NER` | ~413 MB | Cached model snapshot |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | ~479 MB | Cached model snapshot (currently ~957 MB across 2 cached revisions) |
| `papluca/xlm-roberta-base-language-detection` | ~1.0 GB | Cached model snapshot |
| **Total Hugging Face Cache** | **~2.4 GB** | Stored outside the repo in `~/.cache/huggingface` |

### 2. Project Setup & Code (Workspace) — **~831 MB total**
| Component | Disk Size | Notes |
| :--- | :---: | :--- |
| `.venv/` | 829 MB | Python 3.14 environment (`torch`, `transformers`, `flask`, and dependencies) |
| `assets/` | ~1.9 MB | Demo screenshots (`cli_demo.png`, `gui_demo.png`, `web_demo.png`) |
| `uv.lock` | 176 KB | Locked dependency graph |
| `interfaces/` | 44 KB | CLI, GUI, and Flask web app + HTML templates |
| `src/` | 28 KB | Core auth, database, and NLP service package |
| `db.json` | 4 KB | Local JSON user store |

---

## Project Structure

```text
nlp-project-practice/
├── assets/                          # Demo screenshots for CLI, GUI, and Web
│   ├── cli_demo.png
│   ├── gui_demo.png
│   └── web_demo.png
├── interfaces/                      # Presentation / UI layers
│   ├── templates/                   # Jinja2 HTML templates for Flask
│   │   ├── language.html
│   │   ├── login.html
│   │   ├── ner.html
│   │   ├── profile.html
│   │   ├── register.html
│   │   └── sentiment.html
│   ├── cli.py                       # Command-line interface
│   ├── gui.py                       # Tkinter desktop GUI
│   └── web.py                       # Flask web server (port 5001)
├── src/
│   └── nlp_project_practice/        # Shared core package
│       ├── __init__.py
│       ├── auth_service.py          # Auth wrapper (registration & login)
│       ├── database.py              # JSON-backed user storage (db.json)
│       └── nlp_services.py          # Hugging Face NER, sentiment, language pipelines
├── db.json                          # Local user database
├── pyproject.toml                   # Project metadata & dependencies (uv / Python >=3.14)
├── uv.lock
└── README.md
```

---

## Setup & Running

### Prerequisites
- **Python `>=3.14`** (configured in `pyproject.toml`)
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`
- ~3.3 GB free disk space (for `.venv` + cached Hugging Face models)

### 1. Install dependencies
```bash
uv sync
```
*(Or activate `.venv` and install in editable mode with `pip install -e .`.)*

### 2. Run any interface

- **CLI:**
  ```bash
  uv run python interfaces/cli.py
  ```
- **Desktop GUI (Tkinter):**
  ```bash
  uv run python interfaces/gui.py
  ```
- **Web App (Flask):**
  ```bash
  uv run python interfaces/web.py
  ```
  Then open **`http://127.0.0.1:5001`** in your browser *(port `5001` avoids macOS AirPlay Receiver on port `5000`)*.

---

## Tech Stack
- **Language:** Python 3.14
- **NLP / ML:** Hugging Face `transformers`, PyTorch (`torch`)
- **Web:** Flask + Jinja2
- **Desktop GUI:** `tkinter`
- **Storage:** Local JSON (`db.json`)
- **Package Management:** `uv` (`uv_build`)
