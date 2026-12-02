# Chat_bot

Simple Python 3 CLI chatbot project configured with `pipenv`, an in-project `.venv`, `pylint`, and VS Code settings.

## What Was Added

- **`.venv/`**: In-project Python `3.12.10` virtual environment.
- **`Pipfile` & `Pipfile.lock`**: Pipenv configuration with `pylint` under `[dev-packages]` and Python `3.12` under `[requires]`.
- **`.vscode/settings.json`**: VS Code workspace configuration that:
  - Sets `python.defaultInterpreterPath` to `${workspaceFolder}/.venv/Scripts/python.exe`
  - Sets `python.venvPath` to `${workspaceFolder}`
  - Enables `python.terminal.activateEnvironment`
  - Configures `pylint.importStrategy` (`fromEnvironment`) and `pylint.interpreter` to use the `.venv` installation

## How to Run

Open a PowerShell terminal in `F:\AI Engineer Way\Chat_bot`:

```powershell
cd "F:\AI Engineer Way\Chat_bot"
```

### Option 1: Using `.venv` directly (PowerShell)

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Run the chatbot:

```powershell
python chat_bot.py
```

Run `pylint` on the code:

```powershell
python -m pylint chat_bot.py
```

Or run without activating the shell:

```powershell
& .\.venv\Scripts\python.exe chat_bot.py
& .\.venv\Scripts\python.exe -m pylint chat_bot.py
```

### Option 2: Using Pipenv (PowerShell)

> **Note:** On Windows environments where `pipenv.exe` is blocked by an Application Control policy, invoke Pipenv via `python -m pipenv`.

Run the chatbot:

```powershell
python -m pipenv run python chat_bot.py
```

Run `pylint`:

```powershell
python -m pipenv run pylint chat_bot.py
```

Start an interactive Pipenv shell:

```powershell
python -m pipenv shell
```

### Installing Additional Packages

Keep new packages inside the project's `.venv` by setting `PIPENV_VENV_IN_PROJECT`:

```powershell
$env:PIPENV_VENV_IN_PROJECT = "1"
python -m pipenv install <package-name>
```

## VS Code Setup

Open the `F:\AI Engineer Way\Chat_bot` folder directly in VS Code so `.vscode/settings.json` (`${workspaceFolder}/.venv/Scripts/python.exe`) is picked up automatically for both the Python interpreter and the Pylint extension.
