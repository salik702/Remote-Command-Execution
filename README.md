



<div align="center">

<!-- Animated Banner -->
<img src="https://capsule-render.vercel.app/api?type=shark&color=0:07111f,50:0f4c75,100:07111f&height=200&section=header&text=REMOTE%20COMMAND%20EXECUTION&fontSize=52&fontColor=ffffff&animation=fadeIn&fontAlignY=45&desc=Safe%20Linux%20Command%20Learning%20Tool&descAlignY=68&descSize=20&descColor=93c5fd" width="100%"/>

<!-- Typing Animation -->
<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=800&size=22&duration=2600&pause=700&color=60A5FA&center=true&vCenter=true&repeat=true&width=820&height=55&lines=%F0%9F%90%A7+Safe+Linux+Command+Execution+Environment;%F0%9F%9A%80+Flask+Backend+%2B+Vanilla+JS+Frontend;%F0%9F%9B%A1%EF%B8%8F+Strict+Whitelisted+Command+Security;%F0%9F%92%BB+Optimized+for+WSL2+Ubuntu+Workspaces" alt="Typing SVG" />
</a>

<br/>

<!-- Badges -->
<p>
  <img src="https://img.shields.io/badge/BACKEND-FLASK-000000?style=for-the-badge&logo=flask&logoColor=white&labelColor=07111f" />
  <img src="https://img.shields.io/badge/FRONTEND-JS%20%2F%20HTML-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black&labelColor=07111f" />
  <img src="https://img.shields.io/badge/ENV-WSL2%20%2F%20UBUNTU-E95420?style=for-the-badge&logo=ubuntu&logoColor=white&labelColor=07111f" />
  <img src="https://img.shields.io/badge/STATUS-READY-22c55e?style=for-the-badge&logo=statuspage&logoColor=white&labelColor=07111f" />
</p>

<p>
  <img src="https://img.shields.io/badge/DOCKER-SUPPORTED-2496ED?style=for-the-badge&logo=docker&logoColor=white&labelColor=07111f" />
  <img src="https://img.shields.io/badge/SECURITY-WHITELISTED-f97316?style=for-the-badge&logo=guardedid&logoColor=white&labelColor=07111f" />
  <img src="https://img.shields.io/badge/LICENSE-MIT-blue?style=for-the-badge&labelColor=07111f" />
</p>

<br/>

</div>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

https://github.com/user-attachments/assets/49860bf6-e396-4d8c-bb72-68742a240000

## `> SYSTEM.INIT — WHAT IS THIS PROJECT?`

**Remote Command Execution** is a lightweight, secure web application designed for learning and practicing Linux commands. It provides a safe sandbox environment where users can interact with a Linux shell (via WSL2 or Docker) through a polished web interface. 

The project is built with safety as a priority, implementing a strict command whitelist and execution timeouts to prevent unauthorized system access while still providing an authentic shell experience.

<br/>

<div align="center">

|       `MODULE`       | `ROLE`                                                                     |   `STATE`   |
| :------------------: | :------------------------------------------------------------------------- | :---------: |
|   🌐 Flask Server    | Handles API requests and executes whitelisted commands in WSL2             | `✅ READY`  |
|  🎨 Web Interface    | Modern, responsive UI for command entry and output display                  | `✅ ACTIVE` |
| 🛡️ Security Engine    | Enforces whitelisting, directory sandboxing, and timeouts                  | `🟢 ONLINE` |
|   🐳 Docker Layer    | Provides containerized environment for consistent behavior                 |  `⚡ READY`  |
|     🏗️ Workspace      | Automatic creation of `/tmp/linux-learn-workspace` for safe experimentation |  `⚡ LIVE`  |

</div>

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> PROJECT.FEATURES — WHAT YOU GET`

This project includes:

- **Interactive Shell UI**: A clean, browser-based terminal emulator.
- **Safety First Architecture**: Commands are restricted to a safe, educational subset.
- **WSL2 Integration**: Deep integration with Windows Subsystem for Linux for native performance.
- **Containerized Deployment**: Ready-to-use Docker and Docker Compose configurations.
- **Instant Setup**: Automated workspace creation and environment configuration.

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> EXECUTION.PIPELINE — HOW IT WORKS`

```
╔══════════════════════════════════════════════════════════════════╗
║             REMOTE COMMAND EXECUTION PROCESS FLOW                ║
╠══════════════════════════════════════════════════════════════════╣
║                                                                  ║
║   [01]  ⌨️  COMMAND INPUT                                         ║
║         └─► User enters a Linux command via the Web UI           ║
║                                                                  ║
║   [02]  🛡️  SECURITY VALIDATION                                   ║
║         └─► Backend checks command against strict whitelist       ║
║         └─► Prevents piping, redirection, or unsafe flags        ║
║                                                                  ║
║   [03]  🚀  SHELL EXECUTION                                        ║
║         └─► Executes in `/tmp/linux-learn-workspace`             ║
║         └─► Runs via `wsl.exe` (Windows) or native shell (Linux) ║
║         └─► Hard 15-second execution timeout enforced             ║
║                                                                  ║
║   [04]  📊  OUTPUT CAPTURE                                        ║
║         └─► Captures stdout and stderr from the process          ║
║         └─► Generates helpful explanations for commands          ║
║                                                                  ║
║   [05]  ✅  UI RENDERING                                          ║
║         └─► Formatted output and status returned to browser      ║
║         └─► Terminal history updated in the frontend             ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
```

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> SECURITY.SPEC — WHITELIST DETAILS`

<div align="center">

| `PARAMETER`          |                               `VALUE`                               |
| :------------------- | :-----------------------------------------------------------------: |
| 🧪 Task              |                   Secure Linux Command Execution                    |
| 🚀 Backend           |                         Python 3.x / Flask                          |
| 📂 Workspace         |                   `/tmp/linux-learn-workspace`                      |
| 🏷️ Allowed Commands   |      `ls`, `pwd`, `mkdir`, `cat`, `echo`, `whoami`, `date`        |
| ⏱️ Timeout           |                            `15 Seconds`                             |
| 🛡️ Isolation         |              WSL2 Sandbox or Docker Container               |
| 🌐 Interface         |                      Vanilla JS + CSS Frontend                      |

</div>

<br/>

### `> COMMAND MAPPING`

- `ls` → List files and directories
- `pwd` → Print working directory
- `mkdir` → Create new directories
- `cat` → Display file contents
- `echo` → Print text to terminal
- `whoami` → Display current user
- `date` → Display system time

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> STACK.LOAD — TECHNOLOGIES`

<div align="center">

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" />
<img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" />
<img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" />
<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" />
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" />
<img src="https://img.shields.io/badge/Shell-4EAA25?style=for-the-badge&logo=gnu-bash&logoColor=white" />

</div>

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> LOCAL.SETUP — RUN IT ON YOUR MACHINE`

### Recommended: WSL2 (Ubuntu)

```bash
# Clone the repository
 git clone <your-repo-url>
 cd Remote-Command-Execution

# Create and activate a virtual environment
 python3 -m venv .venv
 source .venv/bin/activate

# Install dependencies
 pip install -r backend/requirements.txt

# Start the Flask backend
 python3 backend/app.py

# In a new terminal, serve the frontend
 python3 -m http.server 8000 --directory frontend
```

### Alternative: Windows (Launch Script)
Simply run the provided `start.bat` file to initialize the backend components, ensuring you have WSL2 installed and configured.

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> API.ROUTES — BACKEND ENDPOINTS`

| `METHOD` | `ROUTE` | `DESCRIPTION`                                               |
| :------: | :------ | :---------------------------------------------------------- |
|  `GET`   | `/health` | Health check route showing config and whitelist            |
|  `POST`  | `/execute` | Primary endpoint for running whitelisted commands          |
|  `GET`   | `/setup` | Serves the environment setup documentation page            |
|  `GET`   | `/`     | Serves the main `index.html` frontend                      |

<br/>

### Example Request

```json
{
  "command": "ls -la"
}
```

### Example Response

```json
{
  "status": "success",
  "output": "total 8\ndrwxr-xr-x 2 user user 4096...",
  "explanation": "Lists files and folders in the current directory."
}
```

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> PROJECT.STRUCTURE — REPO LAYOUT`

```text
Remote Command Execution/
├── backend/
│   ├── app.py              # Flask Server & Execution Logic
│   └── requirements.txt    # Python Dependencies
├── frontend/
│   ├── index.html          # Main Shell UI
│   ├── script.js           # Frontend Logic & API calls
│   └── style.css           # Modern Terminal Styling
├── docker/
│   ├── Dockerfile          # Container Definition
│   └── docker-compose.yml  # Multi-container orchestration
├── vm/                     # Virtual Machine configurations
├── start.bat               # Windows Startup Utility
└── README.md               # You are here
```

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> DEPLOYMENT.NOTES — IMPORTANT`

- **Sandbox Workspace**: The app defaults to `/tmp/linux-learn-workspace`. Ensure the backend has permissions to create/delete this folder.
- **Security Warning**: This tool is intended for local educational use. Do **not** expose the API to the public internet without additional authentication layers.
- **WSL Pathing**: If running on Windows, the backend uses `wsl.exe`. Ensure Ubuntu is set as your default WSL distribution.

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

## `> CONTRIBUTION.PROTOCOL — GET INVOLVED`

Contributions are welcome! If you'd like to improve the command parsing, add more whitelisted tools, or enhance the UI animations:

```bash
git checkout -b feature/cool-new-command
git add .
git commit -m "feat: added support for grep"
git push origin feature/cool-new-command
```

<br/>

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/fire.png" width="100%"/>

<div align="center">

<!-- Animated Name + Role Waving Footer Banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:07111f,40:0d2137,70:0f4c75,100:07111f&height=200&section=footer&text=SALIK%20AHMAD&fontSize=52&fontColor=ffffff&animation=twinkling&fontAlignY=45&desc=AI%20%2F%20ML%20Engineer%20%E2%80%A2%20Full%20Stack%20Developer&descAlignY=68&descSize=16&descColor=93c5fd" width="100%"/>

<br/>

<!-- Animated Typing Footer -->
<a href="https://salikahmad.vercel.app/">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=700&size=16&duration=3000&pause=900&color=60A5FA&center=true&vCenter=true&repeat=true&width=820&height=45&lines=Building+safe+environments+for+linux+learning.;Flask+API+%2B+Vanilla+JS+Web+Terminal.;WSL2+Integration+%2B+Docker+Support.;Visit+%E2%86%92+salikahmad.vercel.app" alt="Footer Typing" />
</a>

<br/><br/>

<!-- Social Links -->
<a href="https://salikahmad.vercel.app/" target="_blank">
  <img src="https://img.shields.io/badge/🌐%20Website-salikahmad.vercel.app-38bdf8?style=for-the-badge&labelColor=07111f&color=0f4c75" />
</a>
&nbsp;
<a href="https://www.linkedin.com/in/salik-ahmad-programmer/" target="_blank">
  <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=07111f" />
</a>
&nbsp;
<a href="https://github.com/SalikAhmad702" target="_blank">
  <img src="https://img.shields.io/badge/GitHub-Profile-ffffff?style=for-the-badge&logo=github&logoColor=black&labelColor=07111f" />
</a>

<br/><br/>

<sub>⭐ Star this repo if it helped you learn Linux!</sub>

</div>
