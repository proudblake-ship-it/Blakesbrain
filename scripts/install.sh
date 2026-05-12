#!/usr/bin/env bash
set -euo pipefail

# AIOS Brain — Installation Script
# Run this once after unzipping the starter kit.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(dirname "$SCRIPT_DIR")"

echo ""
echo "================================================"
echo "  AIOS Brain — Setup"
echo "================================================"
echo ""

# --------------------------------------------------
# 1. Check prerequisites
# --------------------------------------------------
echo "[1/4] Checking prerequisites..."

MISSING=()

if ! command -v node &>/dev/null; then
    MISSING+=("node — install from https://nodejs.org")
fi

if ! command -v claude &>/dev/null; then
    MISSING+=("claude — run: npm install -g @anthropic-ai/claude-code")
fi

if command -v gws &>/dev/null; then
    echo "  GWS CLI: $(gws --version 2>&1 | head -1)"
else
    echo "  GWS CLI: not installed (optional — install later with: npm install -g @googleworkspace/cli)"
fi

if ! command -v python3 &>/dev/null; then
    echo "  Python3 not found — Telegram bot won't work without it."
    echo "  Install from https://python.org (optional for core features)"
else
    echo "  Python: $(python3 --version 2>&1 | awk '{print $2}')"
    # Ensure pip is available inside a venv
    if ! command -v pip3 &>/dev/null && ! command -v pip &>/dev/null; then
        python3 -m ensurepip --default-pip &>/dev/null 2>&1 || true
    fi
fi

if command -v node &>/dev/null; then
    echo "  Node: $(node --version)"
fi

if command -v claude &>/dev/null; then
    echo "  Claude Code: installed"
fi

if [ ${#MISSING[@]} -gt 0 ]; then
    echo ""
    echo "  WARNING: Missing tools:"
    for tool in "${MISSING[@]}"; do
        echo "    - $tool"
    done
    echo ""
    echo "  Install these, then re-run this script."
    echo "  (Continuing anyway to set up directories...)"
    echo ""
fi

echo ""

# --------------------------------------------------
# 2. Create .env from template
# --------------------------------------------------
echo "[2/4] Setting up environment..."

if [ -f "$ROOT_DIR/.env" ]; then
    echo "  .env already exists — skipping."
else
    cp "$ROOT_DIR/.env.example" "$ROOT_DIR/.env"
    echo "  Created .env from .env.example"
    echo "  >> Edit .env and add your keys before connecting tools."
fi
echo ""

# --------------------------------------------------
# 3. Create directories
# --------------------------------------------------
echo "[3/4] Creating workspace directories..."

mkdir -p "$ROOT_DIR/memory"
mkdir -p "$ROOT_DIR/plans"
mkdir -p "$ROOT_DIR/tasks"
mkdir -p "$ROOT_DIR/data"
mkdir -p "$ROOT_DIR/reference"
mkdir -p "$ROOT_DIR/outputs/inbox/requires-reply"
mkdir -p "$ROOT_DIR/outputs/inbox/forwarded-to-xero"
mkdir -p "$ROOT_DIR/outputs/inbox/flagged"
mkdir -p "$ROOT_DIR/outputs/inbox/drafts"
mkdir -p "$ROOT_DIR/outputs/meeting-notes"
mkdir -p "$ROOT_DIR/outputs/follow-ups"
mkdir -p "$ROOT_DIR/outputs/charts"

echo "  All directories created."
echo ""

# --------------------------------------------------
# 4. Install Python dependencies (if Python available)
# --------------------------------------------------
echo "[4/4] Python setup..."

if command -v python3 &>/dev/null; then
    # Use python3 -m pip (most reliable across all setups)
    python3 -m pip install --quiet python-telegram-bot python-dotenv requests 2>/dev/null || {
        # Fallback: try ensurepip then retry
        python3 -m ensurepip --default-pip &>/dev/null 2>&1 || true
        python3 -m pip install --quiet python-telegram-bot python-dotenv requests 2>/dev/null || true
    }
    echo "  Python packages installed (telegram bot dependencies)."
else
    echo "  Python not available — skipping (optional for core features)."
fi
echo ""

# --------------------------------------------------
# 5. Initialize git
# --------------------------------------------------
if [ ! -d "$ROOT_DIR/.git" ]; then
    cd "$ROOT_DIR"
    git init --quiet
    echo "  Initialized git repository."
    echo ""
fi

# --------------------------------------------------
# Done
# --------------------------------------------------
echo "================================================"
echo "  Setup Complete!"
echo "================================================"
echo ""
echo "  Next steps:"
echo "  1. Fill in Soul.md and User.md with your details"
echo "  2. Edit .env to add your API keys (Telegram token, etc.)"
echo "  3. Open Claude Code:  claude"
echo "  4. Type /prime to start your first session"
echo ""
echo "  Optional (later):"
echo "  - Google Workspace CLI: npm install -g @googleworkspace/cli && gws auth login"
echo "  - Run /init-telegram to connect your phone"
echo ""
