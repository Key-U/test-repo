# test-repo

## Install Claude Code on Ubuntu 24.04

### Quick Install (recommended)

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

### Using the provided script

The included script installs dependencies and Claude Code in one step:

```bash
bash install-claude-code.sh
```

### Manual step-by-step

1. **Update packages and install dependencies:**

   ```bash
   sudo apt-get update -y
   sudo apt-get install -y curl git ripgrep
   ```

2. **Install Claude Code:**

   ```bash
   curl -fsSL https://claude.ai/install.sh | bash
   ```

3. **Verify the installation:**

   ```bash
   claude doctor
   ```

4. **Start Claude Code in your project:**

   ```bash
   cd your-project
   claude
   ```

### Requirements

- Ubuntu 20.04+ (tested on 24.04)
- 4 GB+ RAM
- Internet connection
- A Claude Pro, Max, Teams, or Enterprise plan (or API access via Console/Bedrock/Vertex)

### Installing a specific version

```bash
# Latest (default)
curl -fsSL https://claude.ai/install.sh | bash

# Stable (roughly one week behind latest)
curl -fsSL https://claude.ai/install.sh | bash -s stable

# Specific version
curl -fsSL https://claude.ai/install.sh | bash -s 1.0.58
```

See the [official docs](https://docs.anthropic.com/en/docs/claude-code) for more details.