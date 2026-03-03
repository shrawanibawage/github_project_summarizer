# GitHub Summarizer - Setup Guide

Complete step-by-step guide to set up and use the GitHub Summarizer system.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Installation Steps](#installation-steps)
3. [API Key Setup](#api-key-setup)
4. [First Run](#first-run)
5. [Troubleshooting](#troubleshooting)

## Prerequisites

Before you start, make sure you have:

### System Requirements
- **Python**: Version 3.8 or higher
  - Check with: `python --version`
  - Download from: https://www.python.org/downloads/
  
- **Git** (optional, for cloning): https://git-scm.com/

- **Text Editor or IDE** (optional):
  - VS Code: https://code.visualstudio.com/
  - PyCharm: https://www.jetbrains.com/pycharm/

### Online Accounts (Required)
1. **GitHub Account** - For accessing repositories
   - Free account: https://github.com

2. **LLM API Account** - Choose ONE:
   - **Claude (Anthropic)**: https://console.anthropic.com
   - **OpenAI**: https://platform.openai.com

## Installation Steps

### Step 1: Get the Project

**Option A: If you already have the project folder**
```bash
cd "d:\Projects\Github Summarizer"
```

**Option B: Clone from GitHub (if publishing your version)**
```bash
git clone https://github.com/yourusername/github-summarizer.git
cd github-summarizer
```

### Step 2: Create Python Virtual Environment

This keeps dependencies isolated from your system Python.

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal line.

### Step 3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs all required Python packages:
- `requests` - For HTTP requests
- `PyGithub` - GitHub API wrapper
- `python-dotenv` - Environment variables
- `anthropic` - Claude API
- `openai` - OpenAI API
- `flask` - Web framework for the UI
- `markdown2` - Convert markdown to HTML
- And others...

After installation you can run the command-line tool as described below, or start the web interface with:

```bash
python -m src.app
```

Then point your browser at http://127.0.0.1:5000 to access the UI.

### Step 4: Verify Installation

```bash
python -c "import github; import anthropic; print('✓ Dependencies installed successfully')"
```

## API Key Setup

### Getting GitHub Token

1. Go to https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Fill out the form:
   - **Note**: `GitHub Summarizer`
   - **Expiration**: `90 days` (or your preference)
   - **Select scopes**: Check only `repo` (to read public/private repos)
4. Click **"Generate token"**
5. **Copy the token** (it won't show again!)

### Getting Claude API Key (Recommended)

1. Go to https://console.anthropic.com
2. Sign up or log in
3. Go to **API keys** section
4. Click **Create Key**
5. Give it a name: `GitHub Summarizer`
6. **Copy the key** and save it safely

### Getting OpenAI API Key (Alternative)

1. Go to https://platform.openai.com
2. Sign up or log in
3. Go to **API keys** in left sidebar
4. Click **Create new secret key**
5. Name it `GitHub Summarizer`
6. **Copy the key** and save it safely

### Setting Up Environment Variables

1. Copy the example file:
```bash
cp .env.example .env
```

Or on Windows:
```bash
copy .env.example .env
```

2. Open `.env` in a text editor and fill in:

```env
# Your GitHub personal access token
GITHUB_TOKEN=ghp_ABC123DEF456GHI789JKL...

# For Claude (RECOMMENDED):
ANTHROPIC_API_KEY=sk-ant-ABC123DEF456GHI789JKL...
LLM_PROVIDER=claude

# OR for OpenAI (ALTERNATIVE):
# OPENAI_API_KEY=sk-ABC123DEF456GHI789JKL...
# LLM_PROVIDER=openai

# Output directory for generated files
OUTPUT_DIR=./outputs

# Documentation language
DOCUMENTATION_LANGUAGE=en
```

3. **Save the file** and keep it secure (never commit to Git!)

**Security Note:** The `.env` file is in `.gitignore` to prevent accidentally sharing your API keys.

## First Run

### Test the Setup

```bash
# Test if everything is configured correctly
python main.py https://github.com/torvalds/linux
```

This will:
1. Analyze the Linux kernel repository
2. Generate documentation
3. Create diagrams
4. Produce a markdown report

**Expected Output:**
```
============================================================
🚀 GitHub Repository Summarizer
============================================================

📍 Repository: https://github.com/torvalds/linux

⏳ Step 1: Analyzing repository...
✅ Repository analyzed: linux

⏳ Step 2: Generating documentation...
✅ Documentation generated

⏳ Step 3: Creating architecture diagrams...
✅ Architecture diagrams created

...

✨ Summary
============================================================
Repository: linux
Language: C
Tech Stack: C, Make, Build System, ...

Generated Files:
  📄 Report: ./outputs/linux_documentation_20240102_143022.md
  📊 Mermaid Diagram: ./outputs/linux_architecture_mermaid.mmd
  📋 Text Diagram: ./outputs/linux_architecture_text.txt

📂 All outputs saved to: d:\Projects\Github Summarizer\outputs
```

### Check Generated Files

Look in the `outputs/` folder for:
1. `linux_documentation_*.md` - Main documentation
2. `linux_architecture_mermaid.mmd` - Diagram in Mermaid format
3. `linux_architecture_text.txt` - ASCII diagram

### Try Your Own Repository

```bash
python main.py https://github.com/facebook/react
```

Replace with any public GitHub repository!

## Practical Examples

### Example 1: Analyze a Python Project

```bash
python main.py https://github.com/django/django
```

### Example 2: Analyze a JavaScript Project

```bash
python main.py https://github.com/vercel/next.js
```

### Example 3: Analyze a Go Project

```bash
python main.py https://github.com/golang/go
```

## Using the System Programmatically

```python
from src.github_analyzer import GitHubAnalyzer
from src.documentation_generator import DocumentationGenerator
from src.config import Config

# Validate configuration
Config.validate()

# Analyze repository
analyzer = GitHubAnalyzer(Config.GITHUB_TOKEN)
analysis = analyzer.analyze_repository("https://github.com/facebook/react")

# Generate documentation
doc_gen = DocumentationGenerator()
documentation = doc_gen.generate_documentation(analysis)

# Use the data
print(analysis['name'])
print(documentation['overview'])
```

See `example_usage.py` for more examples.

## Configuration Options

### Environment Variables in `.env`

| Variable | Required | Example | Purpose |
|----------|----------|---------|---------|
| `GITHUB_TOKEN` | Yes | `ghp_xxxxx` | GitHub API access |
| `ANTHROPIC_API_KEY` | If claude | `sk-ant-xxxxx` | Claude API access |
| `OPENAI_API_KEY` | If openai | `sk-xxxxx` | OpenAI API access |
| `LLM_PROVIDER` | Yes | `claude` | Choose: claude or openai |
| `OUTPUT_DIR` | No | `./outputs` | Where to save files |
| `DOCUMENTATION_LANGUAGE` | No | `en` | Output language |

### Edit in Code

In `src/config.py`:

```python
class Config:
    MAX_FILES_TO_ANALYZE = 100      # Files to analyze
    MAX_FILE_SIZE = 100000          # Max file size (bytes)
    GITHUB_API_TIMEOUT = 30         # API timeout (seconds)
    LLM_API_TIMEOUT = 60            # LLM timeout (seconds)
    MAX_RETRIES = 3                 # Retry attempts
```

## Troubleshooting

### Problem: "GITHUB_TOKEN is required"

**Solution:**
1. Create `.env` file from `.env.example`
2. Add your GitHub token to `GITHUB_TOKEN`
3. Save the file

### Problem: "API key not found"

**Solution:**
1. Check `.env` file exists in project root
2. Verify `ANTHROPIC_API_KEY` or `OPENAI_API_KEY` is set
3. Make sure `LLM_PROVIDER` matches your key

### Problem: "Repository not found"

**Solution:**
1. Check the GitHub URL is correct
2. Verify the repository is public
3. Try a known repository: `https://github.com/facebook/react`

### Problem: "API rate limit exceeded"

**Solution:**
- GitHub API: Wait an hour before next request
- LLM API: Upgrade to paid plan for higher limits
- Or analyze smaller repositories

### Problem: "ModuleNotFoundError"

**Solution:**
```bash
# Make sure virtual environment is activated
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Problem: "Python: command not found"

**Solution:**
- Install Python from https://python.org
- Add Python to PATH
- Use `python3` instead of `python` on some systems

### Problem: Slow performance

**Solution:**
- This is normal for large repositories
- First analysis takes longer (API calls)
- Reduce `MAX_FILES_TO_ANALYZE` in config
- Analyze smaller repositories for testing

## Next Steps

1. **Try different repositories**
   ```bash
   python main.py https://github.com/user/repo
   ```

2. **Customize output**
   - Edit settings in `.env`
   - Change `OUTPUT_DIR` to save elsewhere

3. **Integrate into your workflow**
   - Use `example_usage.py` as a template
   - Embed the system in your own Python project

4. **Explore generated documentation**
   - Read the markdown files generated
   - Look at the architecture diagrams
   - Check the tech stack analysis

## Advanced Usage

### Batch Process Multiple Repositories

Create a script:
```python
import subprocess

repos = [
    "https://github.com/facebook/react",
    "https://github.com/torvalds/linux",
    "https://github.com/golang/go",
]

for repo in repos:
    subprocess.run(["python", "main.py", repo])
```

### Custom Output Directory

```bash
python main.py https://github.com/facebook/react
# Set OUTPUT_DIR in .env to customize location
```

### Change Documentation Language

Edit `.env`:
```env
DOCUMENTATION_LANGUAGE=es  # Spanish
DOCUMENTATION_LANGUAGE=fr  # French
DOCUMENTATION_LANGUAGE=de  # German
```

## Getting Help

1. **Check troubleshooting section above**
2. **Review the README.md** for overview
3. **Check API documentation:**
   - GitHub API: https://docs.github.com/api
   - Claude: https://docs.anthropic.com
   - OpenAI: https://platform.openai.com/docs

4. **Common issues:**
   - API keys: Make sure they're valid and not expired
   - GitHub token: May need repo scope
   - Python version: Use 3.8+

## Success Checklist

After setup, verify:

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with API keys
- [ ] GitHub repository is public
- [ ] First analysis completed successfully
- [ ] Generated files in `outputs/` folder
- [ ] Can read the markdown documentation

If all checked, you're ready to analyze any GitHub repository!

---

**Happy analyzing! 🚀**
