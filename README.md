# The Pythonistas
An IndieWeb-inspired personal blog built with Python and Flask, featuring fashion reviews, music reviews, and a point-and-click adventure game.

**Team:** Katia Yarkov, Kathryna Malixi, Jasleen Sidhu

**Tech Stack:** Python, Flask, Jinja2, HTML/CSS, JSON, SQLAlchemy, SQLite

---

## Prerequisites

Install these before starting:

- **Python 3.10 or newer**: [python.org/downloads](https://www.python.org/downloads/)
  - Check your version with `python3 --version` (Mac/Linux) or `python --version` (Windows)
- **Git**: [git-scm.com/downloads](https://git-scm.com/downloads)

## Dependencies

All Python packages are listed in `requirements.txt` and installed in Step 4 below. The main ones are:

| Package | Purpose |
|---|---|
| Flask | Web framework (routing, sessions, local server) |
| Jinja2 | HTML templating (installed with Flask) |
| Flask-SQLAlchemy / SQLAlchemy | Database connection (set up for future features) |

---

## Setup

### 1. Clone the repo

```bash
git clone <repo-url>
cd <repo-folder-name>
```

### 2. Create a virtual environment

**Mac/Linux:**
```bash
python3 -m venv .venv
```

**Windows:**
```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Mac/Linux:**
```bash
source .venv/bin/activate
```

**Windows (Command Prompt):**
```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the app

```bash
flask --app app run --debug
```

Then open **http://127.0.0.1:5000** (or the address shown in your terminal) in your browser.

- '--debug' restarts the server automatically when you save changes and shows error pages
- Stop the server with **Ctrl + C**