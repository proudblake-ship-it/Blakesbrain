# Shell Aliases — Quick Launch Shortcuts

Set up these shortcuts so you can launch your AIOS from anywhere in your terminal.

---

## Setup

Add the following lines to your shell config file:

- **macOS/Linux (zsh)**: `~/.zshrc`
- **macOS/Linux (bash)**: `~/.bashrc`
- **Windows (Git Bash)**: `~/.bashrc`

```bash
# AIOS — Claude Code shortcuts
# Replace the path below with your actual AIOS folder path

# cs = "Claude Session" — Start a new Claude Code session in your AIOS folder
alias cs="cd ~/Desktop/my-aios && claude"

# cr = "Claude Resume" — Resume the most recent Claude Code session
alias cr="cd ~/Desktop/my-aios && claude --resume"
```

---

## How to Apply

After editing your shell config:

```bash
# Reload your shell config
source ~/.zshrc    # or source ~/.bashrc
```

Or simply close and reopen your terminal.

---

## Usage

Open your terminal and type:

- `cs` — Opens a fresh Claude Code session in your AIOS folder. Use this to start new tasks.
- `cr` — Resumes your last Claude Code session. Use this to pick up where you left off.

---

## Optional: Prime on Launch

If you want Claude to automatically load all your context on every new session, modify the alias:

```bash
alias cs="cd ~/Desktop/my-aios && claude '/prime'"
```

This runs the `/prime` command on startup, which reads Soul.md, User.md, Memory.md, and all context files before you start working.

---

## Tips

- Keep your AIOS folder in a consistent location (Desktop or home directory).
- If you rename or move the folder, update the alias path.
- You can add more aliases for specific workflows:

```bash
# Quick email check
alias ce="cd ~/Desktop/my-aios && claude 'Check my inbox and summarize anything urgent'"

# Morning briefing
alias cm="cd ~/Desktop/my-aios && claude '/prime then give me a morning briefing'"
```
