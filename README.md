# OS Project — Linux Command Learning Tool (WSL2)

Lightweight web UI and Flask backend for safely running a small, whitelisted set of Linux commands inside WSL2 (Ubuntu). Designed for OS coursework and hands-on shell practice.

Key features:

- Browser frontend (`frontend/`) with simple command UI
- Flask backend (`backend/app.py`) that runs commands inside a workspace on WSL2
- Strict command whitelist and short execution timeout for safety

## Quickstart (recommended: WSL2 Ubuntu)

1. Open WSL2 (Ubuntu) and ensure the project folder is mounted (Windows typically mounts at `/mnt/c/...`).
2. Create and activate a Python venv and install backend deps:

```bash
cd /mnt/c/Users/<you>/OneDrive/Desktop/GitHub\ Repo/Remote\ Command\ Execution
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
python3 backend/app.py
```

3. Open the frontend in your browser (or serve it):

```bash
python3 -m http.server 8000 --directory frontend
# visit http://localhost:8000
```

On Windows you can use the provided `start.bat` to help launch the backend, but running from WSL2 gives the most accurate Linux behavior.

## API (backend)

- `GET /health` — service health and configuration (shows `allowed_commands` and `working_directory`).
- `GET /` or `/index.html` — serves `frontend/index.html`.
- `GET /setup` or `/setup.html` — serves `frontend/setup.html`.
- `POST /execute` — run a whitelisted command inside the workspace.

Request format for `/execute`:

```json
{ "command": "ls -la" }
```

Example success response:

```json
{
  "status": "success",
  "output": "...",
  "error": "",
  "explanation": "Lists files and folders in the current directory.",
  "working_directory": "/tmp/linux-learn-workspace"
}
```

## Allowed commands

The backend enforces this exact whitelist (see `backend/app.py`):

- `ls`, `pwd`, `mkdir`, `cat`, `echo`, `whoami`, `date`

The API will return an informative error if a non-whitelisted command is requested.

## Implementation notes

- The Flask app uses WSL (`wsl`/`wsl.exe`) from Windows to run commands inside an Ubuntu distribution when the backend is started on Windows.
- When started inside WSL natively, the backend runs commands directly.
- Workspace directory: `/tmp/linux-learn-workspace` (created automatically).
- Per-command timeout: 15s.

## Project layout

```
Remote Command Execution/
├─ backend/
│  ├─ app.py
│  └─ requirements.txt
├─ frontend/
│  ├─ index.html
│  ├─ setup.html
│  ├─ script.js
│  └─ style.css
├─ docker/
│  ├─ Dockerfile
│  └─ docker-compose.yml
├─ start.bat
├─ README.md
└─ .gitignore
```

## Security & classroom guidance

- This tool is intended for local classroom use only. Do not expose the API to the public internet.
- The whitelist and execution timeout reduce risk, but running commands always carries risk — review `backend/app.py` before exposing to others.

## Next steps (optional)

- Add `CONTRIBUTING.md` and `SECURITY.md` for classroom/assignment workflow.
- Add an integration test for `/execute` and `/health`.
- Provide a small Docker Compose setup that runs the backend inside a Linux container (if you prefer containerized testing).

If you'd like, I can: add `CONTRIBUTING.md`, create a minimal test for the API, or generate a `requirements.txt`/Docker adjustments. Tell me which to do next.
