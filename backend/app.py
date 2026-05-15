"""WSL2-native Flask backend for the Linux Command Learning Tool."""

import os
import shlex
import platform
import shutil
import subprocess
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__)

# Allow local browser origins (Windows Chrome) to call this API.
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=False)

WORKSPACE_DIR = "/tmp/linux-learn-workspace"
WSL_DISTRIBUTION = os.environ.get("LINUX_LEARN_WSL_DISTRO", "Ubuntu").strip()

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

ALLOWED_COMMANDS = {"ls", "pwd", "mkdir", "cat", "echo", "whoami", "date"}

COMMAND_EXPLANATIONS = {
    "ls": "Lists files and folders in the current directory.",
    "pwd": "Prints the current working directory path.",
    "mkdir": "Creates one or more new folders.",
    "cat": "Displays file contents in the terminal.",
    "echo": "Prints text or variables back to the terminal.",
    "whoami": "Shows the current logged-in user name.",
    "date": "Displays the current date and time.",
}


def _mirror_to_console(command: str, result: subprocess.CompletedProcess[str]) -> None:
    print(f"$ {command}", flush=True)
    stdout = (result.stdout or "").rstrip()
    stderr = (result.stderr or "").rstrip()
    if stdout:
        print(stdout, flush=True)
    if stderr:
        print(stderr, flush=True)
    if not stdout and not stderr:
        print("(no output)", flush=True)


def validate_command(command: str):
    """Validate command and return parsed tokens."""
    if not command.strip():
        return None, "Please enter a command."

    try:
        tokens = shlex.split(command, posix=True)
    except ValueError as exc:
        return None, f"Invalid command syntax: {exc}"

    if not tokens:
        return None, "Please enter a command."

    base_cmd = tokens[0]
    if base_cmd not in ALLOWED_COMMANDS:
        allowed = ", ".join(sorted(ALLOWED_COMMANDS))
        return None, f"Command '{base_cmd}' is not allowed. Allowed: {allowed}"

    return tokens, ""


def explain_command(tokens: list[str]) -> str:
    if not tokens:
        return ""
    return COMMAND_EXPLANATIONS.get(tokens[0], "")


def _running_inside_wsl() -> bool:
    return (
        platform.system().lower() == "linux"
        and "microsoft" in platform.release().lower()
    )


def _wsl_executable() -> str:
    return shutil.which("wsl") or shutil.which("wsl.exe") or ""


def _workspace_setup_script() -> str:
    return f"mkdir -p {shlex.quote(WORKSPACE_DIR)}"


def _execute_with_wsl(tokens: list[str]) -> subprocess.CompletedProcess[str]:
    if not _wsl_executable():
        raise RuntimeError("WSL is not available on this Windows machine.")

    command = shlex.join(tokens)
    script = (
        f"set -e\n"
        f"{_workspace_setup_script()}\n"
        f"cd {shlex.quote(WORKSPACE_DIR)}\n"
        f"{command}"
    )

    args = [_wsl_executable(), "-d", WSL_DISTRIBUTION, "--", "bash", "-lc", script]
    return subprocess.run(
        args,
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )


@app.get("/health")
def health():
    return jsonify(
        {
            "status": "ok",
            "service": "linux-command-learning-tool",
            "backend": "wsl2-ubuntu-subprocess",
            "wsl_distribution": WSL_DISTRIBUTION,
            "execution_mode": "wsl" if not _running_inside_wsl() else "native-wsl",
            "working_directory": str(WORKSPACE_DIR),
            "allowed_commands": sorted(ALLOWED_COMMANDS),
        }
    )


@app.get("/")
@app.get("/index.html")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/setup")
@app.get("/setup.html")
def setup():
    return send_from_directory(FRONTEND_DIR, "setup.html")


@app.get("/<path:filename>")
def frontend_assets(filename: str):
    if filename in {"style.css", "script.js"}:
        return send_from_directory(FRONTEND_DIR, filename)
    return jsonify({"error": "Not found"}), 404


@app.post("/execute")
def execute():
    payload = request.get_json(silent=True) or {}
    command = payload.get("command", "")

    if not isinstance(command, str):
        return (
            jsonify(
                {
                    "status": "error",
                    "output": "",
                    "error": "Invalid request: 'command' must be a string.",
                    "explanation": "",
                    "backend": "wsl2-ubuntu-subprocess",
                }
            ),
            400,
        )

    tokens, error = validate_command(command)
    if error:
        return (
            jsonify(
                {
                    "status": "error",
                    "output": "",
                    "error": error,
                    "explanation": "",
                    "backend": "wsl2-ubuntu-subprocess",
                }
            ),
            200,
        )

    explanation = explain_command(tokens)

    if _running_inside_wsl():
        subprocess.run(
            ["mkdir", "-p", WORKSPACE_DIR], capture_output=True, text=True, timeout=15
        )
        result = subprocess.run(
            tokens,
            cwd=WORKSPACE_DIR,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
    else:
        try:
            result = _execute_with_wsl(tokens)
        except RuntimeError as exc:
            return (
                jsonify(
                    {
                        "status": "error",
                        "output": "",
                        "error": str(exc),
                        "explanation": explanation,
                        "backend": "wsl2-ubuntu-subprocess",
                    }
                ),
                500,
            )

    _mirror_to_console(command, result)

    if result.returncode == 0:
        return (
            jsonify(
                {
                    "status": "success",
                    "output": result.stdout,
                    "error": result.stderr,
                    "explanation": explanation,
                    "backend": "wsl2-ubuntu-subprocess",
                    "working_directory": str(WORKSPACE_DIR),
                }
            ),
            200,
        )

    return (
        jsonify(
            {
                "status": "error",
                "output": result.stdout,
                "error": result.stderr or "Command failed.",
                "explanation": explanation,
                "backend": "wsl2-ubuntu-subprocess",
                "working_directory": str(WORKSPACE_DIR),
            }
        ),
        200,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    print("Linux Command Learning Tool backend running in WSL2 Ubuntu")
    print(f"API: http://localhost:{port}")
    print(f"Workspace directory: {WORKSPACE_DIR}")
    app.run(host="0.0.0.0", port=port, debug=False)
