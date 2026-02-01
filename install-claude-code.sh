#!/bin/bash
# Install Claude Code on Ubuntu 24.04
# Usage: bash install-claude-code.sh
# For more info: https://docs.anthropic.com/en/docs/claude-code

set -euo pipefail

echo "=== Claude Code Installer for Ubuntu 24.04 ==="
echo ""

# Check if running on a supported system
if [ -f /etc/os-release ]; then
    . /etc/os-release
    echo "Detected OS: $PRETTY_NAME"
else
    echo "Warning: Could not detect OS version."
fi

echo ""

# Step 1: Update system packages
echo "[1/3] Updating system packages..."
sudo apt-get update -y

# Step 2: Install required dependencies
echo "[2/3] Installing dependencies (curl, git, ripgrep)..."
sudo apt-get install -y curl git ripgrep

# Step 3: Install Claude Code using the official installer
echo "[3/3] Installing Claude Code..."
curl -fsSL https://claude.ai/install.sh | bash

echo ""
echo "=== Installation complete ==="
echo ""
echo "To verify the installation, run:"
echo "  claude doctor"
echo ""
echo "To start using Claude Code, navigate to a project and run:"
echo "  claude"
echo ""
echo "You will need to authenticate on first run."
echo "See https://docs.anthropic.com/en/docs/claude-code for more details."
