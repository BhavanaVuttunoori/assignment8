# FastAPI Calculator – Assignment 8

The Assignment 8 deliverable is a fully tested FastAPI calculator service packaged for local development, Docker usage, and CI. This README documents how the project is structured, what was implemented, and how to reproduce the results.

---

## Project Highlights

- Built with FastAPI and Jinja2 to expose calculator operations through both REST endpoints and a simple web UI.
- Robust arithmetic helpers in `app/operations/__init__.py` with explicit error handling (division by zero).
- Comprehensive automated test suite covering unit, integration, and end-to-end scenarios (pytest + Playwright).
- Structured logging throughout `main.py` to track successful operations and failures.
- Continuous Integration via GitHub Actions to lint, test, and validate every push.
- Containerised delivery: public Docker image available at [`bhavanavuttunoori/assignment8`](https://hub.docker.com/repository/docker/bhavanavuttunoori/assignment8/general).

---

## Getting Started

### 1. Setup Environment

```bash
cd assignment8
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run the Application Locally

```bash
uvicorn main:app --reload
```

Navigate to `http://localhost:8000` for the web UI or hit REST endpoints directly (e.g. `POST http://localhost:8000/add`).

---

## Docker Usage

### Build Locally (optional)

```bash
docker build -t fastapi-calculator .
docker run -p 8000:8000 fastapi-calculator
```

### Pull Prebuilt Image

```bash
docker pull bhavanavuttunoori/assignment8:latest
docker run -p 8000:8000 bhavanavuttunoori/assignment8:latest
```

---

## Testing Strategy

- **Unit Tests** (`tests/unit/test_calculator.py`): verify pure arithmetic functions.
- **Integration Tests** (`tests/integration/test_fastapi_calculator.py`): exercise each API route through FastAPI’s test client.
- **End-to-End Tests** (`tests/e2e/test_e2e.py`): Playwright simulates user actions in the browser.

Run the full suite:

```bash
pytest
```

Playwright is configured via `pytest.ini` and project fixtures in `tests/conftest.py`.

---

## Logging

`main.py` configures Python’s `logging` module at INFO level. Each endpoint logs:

- Startup and request lifecycle events.
- Validation errors surfaced via FastAPI exception handlers.
- Detailed messages when arithmetic operations fail (e.g., division by zero) to aid debugging.

Log statements appear in the console, Docker container logs, and GitHub Actions output.

---

## Continuous Integration

The repository includes a GitHub Actions workflow that runs on every push:

1. Set up Python 3.12.
2. Install dependencies.
3. Execute the pytest suite (unit, integration, e2e).

Ensure screenshots of a successful run are captured for submission requirements.

---

## Assignment Instructions & Deliverables

**Objective**: Enhance and test the FastAPI calculator by implementing logging, automated tests, and CI.

### Implementation Checklist
-  Base FastAPI application configured and running locally.
-  Unit tests cover every operation helper.
-  Integration tests cover every API endpoint.
-  Playwright end-to-end test exercises UI interactions.
-  Logging captures operational insights and errors.
-  Git used for version control with descriptive commits.
-  GitHub Actions workflow runs pytest automatically.

### Submission Package
- GitHub repository containing the full application, tests, CI workflow, and documentation.
- Docker Hub image URL: `https://hub.docker.com/repository/docker/bhavanavuttunoori/assignment8/general`.
- Screenshots demonstrating:
   - Successful GitHub Actions workflow.
   - Application running in the browser.

### Grading Guidelines

| Criterion | Details |
| --- | --- |
| Submission Completeness | Repository and Docker image available; screenshots provided; requirements satisfied. |
| Functionality & Tests  | Application operations correct; unit, integration, and Playwright tests implemented and passing locally and in CI. |

**Learning Outcome**: CLO10 – Create, Consume, and Test REST APIs using Python.

---

## Helpful Commands

| Task | Command |
| --- | --- |
| Format & lint (if configured) | `pytest --maxfail=1 --disable-warnings -q` |
| Run unit tests only | `pytest tests/unit` |
| Run integration tests only | `pytest tests/integration` |
| Run e2e tests only | `pytest tests/e2e` |
| Launch with Docker Compose | `docker compose up --build` |
| Stop Docker Compose | `docker compose down` |
| Tail container logs | `docker logs -f <container>` |

---

## Submission Tips

- Commit frequently with meaningful messages.
- Keep `.env` or secrets out of version control.
- Verify Playwright browsers are installed (`playwright install` after setting up the venv).
- Capture required screenshots before shutting everything down.

AZ

---

# 🧩 1. Install Homebrew (Mac Only)

> Skip this step if you're on Windows.

Homebrew is a package manager for macOS.  
You’ll use it to easily install Git, Python, Docker, etc.

**Install Homebrew:**

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**Verify Homebrew:**

```bash
brew --version
```

If you see a version number, you're good to go.

---

# 🧩 2. Install and Configure Git

## Install Git

- **MacOS (using Homebrew)**

```bash
brew install git
```

- **Windows**

Download and install [Git for Windows](https://git-scm.com/download/win).  
Accept the default options during installation.

**Verify Git:**

```bash
git --version
```

---

## Configure Git Globals

Set your name and email so Git tracks your commits properly:

```bash
git config --global user.name "Your Name"
git config --global user.email "your_email@example.com"
```

Confirm the settings:

```bash
git config --list
```

---

## Generate SSH Keys and Connect to GitHub

> Only do this once per machine.

1. Generate a new SSH key:

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
```

(Press Enter at all prompts.)

2. Start the SSH agent:

```bash
eval "$(ssh-agent -s)"
```

3. Add the SSH private key to the agent:

```bash
ssh-add ~/.ssh/id_ed25519
```

4. Copy your SSH public key:

- **Mac/Linux:**

```bash
cat ~/.ssh/id_ed25519.pub | pbcopy
```

- **Windows (Git Bash):**

```bash
cat ~/.ssh/id_ed25519.pub | clip
```

5. Add the key to your GitHub account:
   - Go to [GitHub SSH Settings](https://github.com/settings/keys)
   - Click **New SSH Key**, paste the key, save.

6. Test the connection:

```bash
ssh -T git@github.com
```

You should see a success message.

---

# 🧩 3. Clone the Repository

Now you can safely clone the course project:

```bash
git clone <repository-url>
cd <repository-directory>
```

---

# 🛠️ 4. Install Python 3.10+

## Install Python

- **MacOS (Homebrew)**

```bash
brew install python
```

- **Windows**

Download and install [Python for Windows](https://www.python.org/downloads/).  
✅ Make sure you **check the box** `Add Python to PATH` during setup.

**Verify Python:**

```bash
python3 --version
```
or
```bash
python --version
```

---

## Create and Activate a Virtual Environment

(Optional but recommended)

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate.bat  # Windows
```

### Install Required Packages

```bash
pip install -r requirements.txt
```

---

# 🐳 5. (Optional) Docker Setup

> Skip if Docker isn't used in this module.

## Install Docker

- [Install Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/)
- [Install Docker Desktop for Windows](https://www.docker.com/products/docker-desktop/)

## Build Docker Image

```bash
docker build -t <image-name> .
```

## Run Docker Container

```bash
docker run -it --rm <image-name>
```

---

# 🚀 6. Running the Project

- **Without Docker**:

```bash
python main.py
```

(or update this if the main script is different.)

- **With Docker**:

```bash
docker run -it --rm <image-name>
```

---

# 📝 7. Submission Instructions

After finishing your work:

```bash
git add .
git commit -m "Complete Module X"
git push origin main
```

Then submit the GitHub repository link as instructed.

---

# 🔥 Useful Commands Cheat Sheet

| Action                         | Command                                          |
| ------------------------------- | ------------------------------------------------ |
| Install Homebrew (Mac)          | `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` |
| Install Git                     | `brew install git` or Git for Windows installer |
| Configure Git Global Username  | `git config --global user.name "Your Name"`      |
| Configure Git Global Email     | `git config --global user.email "you@example.com"` |
| Clone Repository                | `git clone <repo-url>`                          |
| Create Virtual Environment     | `python3 -m venv venv`                           |
| Activate Virtual Environment   | `source venv/bin/activate` / `venv\Scripts\activate.bat` |
| Install Python Packages        | `pip install -r requirements.txt`               |
| Build Docker Image              | `docker build -t <image-name> .`                |
| Run Docker Container            | `docker run -it --rm <image-name>`               |
| Push Code to GitHub             | `git add . && git commit -m "message" && git push` |

---

# 📋 Notes

- Install **Homebrew** first on Mac.
- Install and configure **Git** and **SSH** before cloning.
- Use **Python 3.10+** and **virtual environments** for Python projects.
- **Docker** is optional depending on the project.

---

# 📎 Quick Links

- [Homebrew](https://brew.sh/)
- [Git Downloads](https://git-scm.com/downloads)
- [Python Downloads](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/)
- [GitHub SSH Setup Guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
