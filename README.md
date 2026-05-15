<div align="center">

<img src="https://capsule-render.vercel.app/api?type=wave&color=0:07111f,50:0f4c75,100:07111f&height=160&section=header&text=OS%20Project%20-%20Command%20Line%20Learning%20Tool&fontSize=48&fontColor=ffffff&animation=twinkling" width="100%"/>

<br/>

<p>
  <img src="https://img.shields.io/badge/SUBJECT-Operating%20System%20(Sem%205)-0f4c75?style=for-the-badge&logo=linux&logoColor=white" />
  <img src="https://img.shields.io/badge/PLATFORM-WSL2%20%28Ubuntu%29-009688?style=for-the-badge&logo=ubuntu&logoColor=white" />
  <img src="https://img.shields.io/badge/BACKEND-Flask-000000?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/FRONTEND-HTML%2FJS-2563eb?style=for-the-badge&logo=html5&logoColor=white" />
</p>

</div>

---

## Project Snapshot — What this is

`OS Project` is an educational tool built for the Operating System course (Semester 5). It provides a browser-based frontend and a Flask backend which executes a controlled set of Linux commands inside Ubuntu on WSL2. The goal is to let students safely explore common shell commands and filesystem concepts from a friendly UI.

---

## Quick Highlights

- Purpose: Operating System coursework demonstration and interactive learning.
- Platform: Windows + WSL2 (Ubuntu) — recommended to run backend inside WSL2 for accurate Linux behavior.
- Interfaces: Static frontend in `frontend/` and Flask API in `backend/`.
- Safety: Backend enforces a strict whitelist of allowed commands.

---

## Visual Overview — Execution Flow

```text
[Browser] --(AJAX)--> [Flask API in WSL2] --(exec)-> [Allowed Linux Commands] --> [Result back to Browser]
```

---

## What’s Included

- `backend/` — Flask API (`app.py`) and `requirements.txt`
- `frontend/` — `index.html`, `setup.html`, `script.js`, `style.css`
- `docker/` — optional container files
- `start.bat` — quick Windows helper
- `vm/` — (optional) VM or helper artifacts

---

## Design & Usage (Styled Example)

1. Open WSL2 Ubuntu and start the backend for terminal-accurate output.
2. Open the `frontend/index.html` in your Windows browser (or serve it).
3. Use the UI to run allowed commands inside a sandboxed workspace.

---

## Allowed Commands (example)

- `ls`, `pwd`, `mkdir`, `echo`, `cat` (backend enforces exact whitelist)

---

## Run Locally (WSL2 — recommended)

```bash
# open Ubuntu (WSL2) and run from project root mounted at /mnt/c/...
cd "/mnt/c/Users/<your-user>/OneDrive/Desktop/Sem/Sem 5/Projects/OS Project"
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
python3 backend/app.py
```

Open `frontend/index.html` in your Windows browser or serve it with a local static server:

```bash
python3 -m http.server 8000 --directory frontend
# then visit http://localhost:8000
```

---

## Run From Windows PowerShell (alternative)

```powershell
cd "C:\Users\<your-user>\OneDrive\Desktop\Sem\Sem 5\Projects\OS Project\backend"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Note: backend still runs commands inside WSL2; starting from WSL2 gives terminal visibility.

---

## API Endpoints

- `GET /health` — health check
- `POST /execute` — accepts a JSON payload `{ "command": "ls -la" }` where only whitelisted commands are permitted

Example request:

```json
{ "command": "pwd" }
```

Example response:

```json
{ "stdout": "/home/user/linux-learn-workspace" }
```

---

## Project Structure

```text
OS Project/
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
└─ vm/
```

---

## Safety & Classroom Notes

- This tool is intended for local classroom use only. Do not expose the API publicly.
- The backend enforces a whitelist and runs commands inside a dedicated workspace directory.
- For assignment submissions, include your name and student ID in the PR or a `SUBMISSION.md` file.

---

## Contributing

1. Fork the repo
2. Create a feature branch `feature/your-change`
3. Open a PR with description and test steps

Good ideas: add more command examples, add interactive tutorials, or implement ACLs per user.

---

## License

MIT

---

If you want, I can now: add a matching `CONTRIBUTING.md`, create a GitHub Actions CI file, or tweak wording/tone. Tell me which.
