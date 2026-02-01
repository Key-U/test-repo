# test-repo

## Anthropic Setup Token

A CLI utility for managing your Anthropic API key in local development.

### Usage

```bash
# Set your API token
python setup_token.py set sk-ant-api03-YOUR_KEY_HERE

# Check current token status
python setup_token.py status

# Overwrite an existing token
python setup_token.py set sk-ant-api03-NEW_KEY --force

# Remove the stored token
python setup_token.py remove
```

The token is stored in a `.env` file (excluded from version control via `.gitignore`).