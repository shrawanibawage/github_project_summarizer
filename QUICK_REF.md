# GitHub Summarizer - Quick Reference

A fast lookup guide for common tasks and commands.

## Installation Cheat Sheet

```bash
# 1. Navigate to project
cd "d:\Projects\Github Summarizer"

# 2. Create virtual environment
python -m venv venv

# 3. Activate (Windows)
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Setup environment
copy .env.example .env
# Edit .env with your API keys

# 6. Run
python main.py https://github.com/owner/repo
```

## Commands Reference

### Basic Analysis
```bash
# Analyze a repository
python main.py https://github.com/facebook/react

# With custom owner/repo format
python main.py https://github.com/torvalds/linux

# Any public GitHub repo
python main.py https://github.com/django/django
```

### Web UI
```bash
# Start the Flask-based web interface
python -m src.app
```

Open http://127.0.0.1:5000 in your browser and enter a GitHub link.

### Using Example Script
```bash
# Run example with multiple repos
python example_usage.py
```

### Programmatic Usage
```python
from src.github_analyzer import GitHubAnalyzer
from src.config import Config

Config.validate()
analyzer = GitHubAnalyzer(Config.GITHUB_TOKEN)
analysis = analyzer.analyze_repository("https://github.com/facebook/react")
print(analysis['tech_stack'])
```

## File & Directory Reference

```
GitHub Summarizer/
├── main.py              # Entry point - RUN THIS
├── README.md            # Start here
├── SETUP_GUIDE.md       # Installation instructions
├── FEATURES.md          # Feature documentation
├── QUICK_REF.md         # This file
│
├── .env.example         # Copy to .env and add API keys
├── .env                 # Your secret API keys (NOT in git)
├── .gitignore           # Don't commit these files
├── requirements.txt     # Python dependencies
│
├── src/                 # Core module
│   ├── __init__.py
│   ├── config.py        # Configuration
│   ├── github_analyzer.py
│   ├── documentation_generator.py
│   ├── architecture_diagram_generator.py
│   └── report_generator.py
│
├── outputs/             # Generated files (created at runtime)
│   ├── project_documentation_*.md      # Main report
│   ├── project_architecture_*.mmd      # Mermaid diagram  
│   └── project_architecture_*.txt      # Text diagram
│
└── .github/
    └── copilot-instructions.md
```

## API Keys Setup

### Option 1: Claude (Recommended)

```env
GITHUB_TOKEN=ghp_xxxxx...
ANTHROPIC_API_KEY=sk-ant-xxxxx...
LLM_PROVIDER=claude
```

Get keys:
- GitHub: https://github.com/settings/tokens
- Claude: https://console.anthropic.com/api/keys

### Option 2: OpenAI (Alternative)

```env
GITHUB_TOKEN=ghp_xxxxx...
OPENAI_API_KEY=sk-xxxxx...
LLM_PROVIDER=openai
```

Get keys:
- OpenAI: https://platform.openai.com/api/keys

## Configuration Quick Tweaks

Edit `.env`:

```env
# Change output location
OUTPUT_DIR=C:\Users\YourName\Documents\AnalysisResults

# Change language
DOCUMENTATION_LANGUAGE=es

# Use OpenAI instead of Claude
LLM_PROVIDER=openai
```

Edit `src/config.py`:

```python
MAX_FILES_TO_ANALYZE = 50          # Analyze fewer files
MAX_FILE_SIZE = 50000              # Smaller file limit
GITHUB_API_TIMEOUT = 60            # Longer timeout
```

## Common Repositories to Test

```bash
python main.py https://github.com/facebook/react
python main.py https://github.com/django/django
python main.py https://github.com/torvalds/linux
python main.py https://github.com/golang/go
python main.py https://github.com/kubernetes/kubernetes
python main.py https://github.com/vuejs/vue
python main.py https://github.com/Angular/angular
```

## Output Files

After running `python main.py <repo-url>`:

```
outputs/
├── repo_name_documentation_YYYYMMDD_HHMMSS.md
│   └── Full markdown report with all info
│
├── repo_name_architecture_mermaid.mmd
│   └── Diagram code (viewable in VS Code, GitHub)
│
└── repo_name_architecture_text.txt
    └── ASCII art architecture diagram
```

**Open `.md` files in any text editor or GitHub**

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "GITHUB_TOKEN required" | Create `.env`, add token |
| "API key not found" | Check `.env` has correct key |
| "Module not found" | Activate venv, pip install -r requirements.txt |
| "Repository not found" | Verify URL and repo is public |
| "Rate limit" | Wait 1 hour or upgrade API plan |
| "Slow" | Reduce MAX_FILES_TO_ANALYZE |

## Cost Estimate

| Provider | Cost Per Repo | Notes |
|----------|---------|-------|
| GitHub API | Free | Within rate limits |
| Claude | $0.01-0.05 | Very fast & accurate |
| OpenAI | $0.01-0.03 | Good alternative |
| **Total** | **~$0.02-0.08** | **Very affordable** |

## Performance Expectations

| Repo Size | Time | Output Size |
|-----------|------|-------------|
| Small | 30-60s | 10-15 KB |
| Medium | 1-3 min | 15-20 KB |
| Large | 3-10 min | 20-30 KB |

## Tips & Tricks

### Get Help
```bash
python main.py
# Shows usage instructions
```

### Process Multiple Repos
```python
# Create batch_analyze.py
import subprocess

repos = [
    "https://github.com/facebook/react",
    "https://github.com/django/django"
]

for repo in repos:
    subprocess.run(["python", "main.py", repo])
```

### View Mermaid Diagrams
1. Open `.mmd` file in VS Code
2. Or paste into: https://mermaid.live

### Share Documentation
1. Copy generated `.md` file
2. Upload to GitHub/Confluence/Wiki
3. Share with team

### Customize Reports
1. Edit `src/report_generator.py`
2. Modify markdown template
3. Add custom sections

## Virtual Environment Management

```bash
# Activate
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux

# Check it's active
python -c "import sys; print(sys.prefix)"

# Deactivate
deactivate

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

## Linux/macOS Specific

```bash
# Create venv
python3 -m venv venv

# Activate
source venv/bin/activate

# Run
python3 main.py https://github.com/owner/repo
```

## Windows PowerShell

```powershell
# Activate with full path
& ".\venv\Scripts\Activate.ps1"

# If error, enable execution policy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Run
python main.py https://github.com/owner/repo
```

## Environment Variables Guide

### Where to Set

**`.env` file (best for development):**
```
GITHUB_TOKEN=xxx
ANTHROPIC_API_KEY=xxx
```

**System Environment (for production):**
- Windows: Settings → Environment Variables
- Linux: `export GITHUB_TOKEN=xxx`
- macOS: `export GITHUB_TOKEN=xxx`

## API Key Sources

| Service | URL | Cost |
|---------|-----|------|
| GitHub | https://github.com/settings/tokens | Free |
| Claude | https://console.anthropic.com | Paid |
| OpenAI | https://platform.openai.com | Paid |

## Example Output

Generated report includes:

```markdown
# React - Developer Documentation

## Project Overview
React is a JavaScript library for building user interfaces...

## Tech Stack
- JavaScript/TypeScript
- JSX
- Webpack
- Jest

## Architecture
[Mermaid diagram]

## Getting Started
1. Install Node.js
2. Clone repository
3. Run npm install
...
```

## Next Steps

1. ✅ Install dependencies
2. ✅ Get API keys
3. ✅ Create `.env` file
4. ✅ Test with sample repo
5. ✅ Analyze your repos
6. ✅ Share documentation
7. ✅ Explore features

## Support Resources

- 📖 README.md - Overview
- 📋 SETUP_GUIDE.md - Installation
- ⚙️ FEATURES.md - Full features
- 💬 example_usage.py - Code examples
- 🐛 Troubleshooting in SETUP_GUIDE

---

**Ready to analyze GitHub repos? Start here:**

```bash
python main.py https://github.com/facebook/react
```

Happy coding! 🚀
