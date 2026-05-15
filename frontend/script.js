const API_BASE = 'http://localhost:5000';

const commandInput =
  document.getElementById('command') ||
  document.getElementById('command-input');
const runBtn =
  document.getElementById('runBtn') || document.getElementById('run-btn');
const clearBtn = document.getElementById('clearBtn');
const copyOutputBtn = document.getElementById('copyOutputBtn');
const outputDisplay =
  document.getElementById('output') ||
  document.getElementById('output-display');
const errorDisplay =
  document.getElementById('error') || document.getElementById('error-display');
const statusBanner =
  document.getElementById('status') || document.getElementById('status-banner');
const historyList = document.getElementById('historyList');
const quickButtons = document.querySelectorAll('.chip[data-cmd]');

const history = [];
const MAX_HISTORY = 20;

function setError(message) {
  if (!errorDisplay) {
    return;
  }
  const text = message && message.trim() ? message.trim() : '-';
  errorDisplay.textContent = text;
}

function setOutput(text) {
  if (!outputDisplay) {
    return;
  }
  outputDisplay.textContent = text || '(no output)';
}

function setStatus(message, isError) {
  if (!statusBanner) {
    return;
  }
  statusBanner.textContent = message;
  statusBanner.classList.remove('status-ok', 'status-warn');
  statusBanner.classList.remove('ok', 'err');
  if (isError) {
    statusBanner.classList.add('status-warn', 'err');
  } else {
    statusBanner.classList.add('status-ok', 'ok');
  }
}

function setBusy(isBusy) {
  if (!runBtn) {
    return;
  }
  runBtn.disabled = isBusy;
  runBtn.textContent = isBusy ? 'Running...' : 'Run';
}

function pushHistory(command, status) {
  history.unshift({
    command,
    status,
    time: new Date().toLocaleTimeString(),
  });

  if (history.length > MAX_HISTORY) {
    history.pop();
  }

  renderHistory();
}

function renderHistory() {
  if (!historyList) {
    return;
  }

  if (history.length === 0) {
    historyList.innerHTML = '';
    const empty = document.createElement('li');
    empty.className = 'history-empty';
    empty.textContent = 'No commands yet.';
    historyList.appendChild(empty);
    return;
  }

  historyList.innerHTML = '';

  history.forEach((entry, index) => {
    const item = document.createElement('li');
    item.dataset.index = String(index);

    const cmd = document.createElement('span');
    cmd.className = 'history-cmd';
    cmd.textContent = entry.command;

    const meta = document.createElement('span');
    meta.className = 'history-meta';

    const time = document.createElement('em');
    time.textContent = entry.time;

    const status = document.createElement('strong');
    status.textContent = entry.status;

    meta.appendChild(time);
    meta.appendChild(status);

    item.appendChild(cmd);
    item.appendChild(meta);

    item.addEventListener('click', () => {
      if (history[index] && commandInput) {
        commandInput.value = history[index].command;
        commandInput.focus();
      }
    });

    historyList.appendChild(item);
  });
}

function clearConsole() {
  setOutput('Ready.');
  setError('-');
  if (commandInput) {
    commandInput.value = '';
    commandInput.focus();
  }
}

async function runCommand() {
  if (!commandInput || !runBtn) {
    return;
  }

  const command = commandInput.value.trim();
  if (!command) {
    setError('Please enter a command.');
    return;
  }

  setBusy(true);
  setError('-');
  setStatus('Running command in WSL2 Ubuntu...', false);

  try {
    const response = await fetch(`${API_BASE}/execute`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ command }),
    });

    const data = await response.json();
    const status = data.status || 'error';
    setOutput(data.output || '(no output)');
    setError(data.error || '-');
    pushHistory(command, status);

    if (status === 'success') {
      setStatus(`Executed successfully: ${command}`, false);
    } else {
      setStatus(`Execution failed: ${command}`, true);
    }
  } catch (err) {
    setOutput('');
    setError(`Network error: ${err.message}`);
    pushHistory(command, 'network-error');
    setStatus(`Cannot reach backend at ${API_BASE}`, true);
  } finally {
    setBusy(false);
  }
}

async function checkHealth() {
  try {
    const response = await fetch(`${API_BASE}/health`);
    const data = await response.json();
    const workspace = data.working_directory || 'unknown';
    setStatus(
      `Connected to ${data.backend || 'backend'} at ${workspace}`,
      false,
    );
  } catch (err) {
    setStatus(
      `Cannot reach Flask backend at ${API_BASE}. Start app.py in WSL2.`,
      true,
    );
  }
}

runBtn?.addEventListener('click', runCommand);
clearBtn?.addEventListener('click', clearConsole);

copyOutputBtn?.addEventListener('click', async () => {
  if (!outputDisplay) {
    return;
  }
  try {
    await navigator.clipboard.writeText(outputDisplay.textContent || '');
    const original = copyOutputBtn.textContent;
    copyOutputBtn.textContent = 'Copied';
    setTimeout(() => {
      copyOutputBtn.textContent = original || 'Copy';
    }, 1000);
  } catch (err) {
    setError(`Clipboard error: ${err.message}`);
  }
});

quickButtons.forEach((button) => {
  button.addEventListener('click', () => {
    const cmd = button.getAttribute('data-cmd');
    if (commandInput && cmd) {
      commandInput.value = cmd;
      commandInput.focus();
    }
  });
});

commandInput?.addEventListener('keydown', (event) => {
  if (event.key === 'Enter') {
    event.preventDefault();
    runCommand();
  }
});

checkHealth();
renderHistory();
