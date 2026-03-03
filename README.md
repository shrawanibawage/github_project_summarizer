# GitHub Summarizer - Gen AI System

An intelligent system that analyzes GitHub repositories and automatically generates comprehensive documentation, architecture diagrams, and tech stack analysis using AI language models. Perfect for learners who want to understand code without reading through all files.

## 🎯 Features

- **📖 Automatic Documentation Generation** - Creates detailed, learner-friendly documentation from code analysis
- **🏗️ Architecture Diagrams** - Generates Mermaid diagrams and ASCII representations of system architecture
- **🛠️ Tech Stack Detection** - Automatically identifies technologies, frameworks, and dependencies
- **📚 Learning Resources** - Provides recommended learning materials for each technology
- **🔍 Code Analysis** - Extracts key files, structure, and project metadata
- **📝 Comprehensive Reports** - Generates markdown reports with all information

## 📋 What Gets Generated

For each GitHub repository analyzed, you'll get:

1. **Project Overview** - What the project does and who it's for
2. **Purpose & Goals** - Why the project exists and what problems it solves
3. **Tech Stack Documentation** - Explanation of each technology used
4. **Key Features** - Main capabilities and features
5. **Architecture Diagrams** - Visual representation of system design
6. **Getting Started Guide** - Setup and installation instructions
7. **Project Structure** - File and folder organization
8. **Dependencies List** - Complete list of project dependencies
9. **Learning Resources** - Recommended tutorials and documentation
10. **Implementation Details** - Code patterns and design approaches

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- GitHub Account (for personal access token)
- API Key for LLM (Claude or OpenAI)

### Installation

1. **Clone or navigate to the project:**
```bash
cd "d:\Projects\Github Summarizer"
```

2. **Create virtual environment:**
```bash
python -m venv venv
.\venv\Scripts\activate  # On Windows
# or
source venv/bin/activate  # On macOS/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your API keys:
# - GITHUB_TOKEN: Get from https://github.com/settings/tokens
# - ANTHROPIC_API_KEY or OPENAI_API_KEY: Get from respective platforms
# - LLM_PROVIDER: Set to 'claude' or 'openai'
```

### Usage

Analyze a GitHub repository:

```bash
python main.py https://github.com/owner/repository
```

Example:
```bash
python main.py https://github.com/facebook/react
```

This will generate:
- Markdown documentation report
- Mermaid architecture diagram
- Text-based architecture diagram
- All in the `outputs/` directory

#### Web Interface

A simple web UI is also provided. After installing dependencies (including Flask and markdown2), run:

```bash
python -m src.app
```

Open your browser and navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000). Enter a GitHub repository URL and submit; the system will display the analysis results directly in the browser.

The full markdown report is still saved in the `outputs/` folder.

## 🛠️ Architecture

```
GitHub Repository
    ↓
GitHub Analyzer
    ├─ Fetch repo metadata
    ├─ Extract file structure
    ├─ Detect tech stack
    └─ Get dependencies
    ↓
Documentation Generator (LLM)
    ├─ Project overview
    ├─ Purpose & goals
    ├─ Feature descriptions
    ├─ Architecture explanation
    └─ Learning resources
    ↓
Architecture Diagram Generator
    ├─ Generate Mermaid diagram
    └─ Generate text diagram
    ↓
Report Generator
    └─ Compile markdown report
    ↓
Outputs/
    ├─ project_documentation.md
    ├─ project_architecture_mermaid.mmd
    └─ project_architecture_text.txt
```

## 📦 Project Structure

```
GitHub Summarizer/
├── main.py                           # Entry point
├── requirements.txt                  # Python dependencies
├── .env.example                      # Example environment configuration
│
├── src/
│   ├── config.py                    # Configuration management
│   ├── github_analyzer.py           # GitHub repo analysis
│   ├── documentation_generator.py   # LLM-based documentation
│   ├── architecture_diagram_generator.py  # Diagram generation
│   └── report_generator.py          # Final report compilation
│
├── outputs/                         # Generated documentation (created at runtime)
└── .github/
    └── copilot-instructions.md      # VS Code Copilot configuration
```

## 🔧 Configuration

### Environment Variables

Edit `.env` file with:

```env
# GitHub API Token
GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxx

# LLM Keys (choose one provider)
ANTHROPIC_API_KEY=sk-ant-xxxxxxxx  # For Claude
# OR
OPENAI_API_KEY=sk-xxxxxxxx         # For OpenAI

# Select LLM Provider
LLM_PROVIDER=claude                 # or 'openai'

# Output Configuration
OUTPUT_DIR=./outputs
DOCUMENTATION_LANGUAGE=en
```

### Getting API Keys

**GitHub Token:**
1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control)
4. Copy token to `.env`

**Claude API Key:**
1. Sign up at https://console.anthropic.com
2. Go to API keys
3. Create new key and copy to `.env`

**OpenAI API Key:**
1. Sign up at https://platform.openai.com
2. Go to API keys
3. Create new secret key and copy to `.env`

## 💡 How It Works

### 1. Repository Analysis
- Connects to GitHub API using your token
- Fetches repository metadata (name, description, stars, etc.)
- Extracts file structure and reads key configuration files
- Analyzes dependencies and detects technologies used

### 2. Tech Stack Detection
The system identifies:
- **Languages**: Python, JavaScript, TypeScript, Go, Java, etc.
- **Frameworks**: React, Vue.js, Angular, Django, FastAPI, etc.
- **Databases**: PostgreSQL, MongoDB, Redis, etc.
- **DevOps**: Docker, Kubernetes, GitHub Actions, etc.
- **APIs**: REST, GraphQL, WebSocket, etc.

### 3. AI-Powered Documentation
- Sends repository analysis to LLM (Claude or OpenAI)
- Generates clear, beginner-friendly explanations
- Creates documentation suitable for learners
- Explains tech stack, architecture, and features

### 4. Architecture Diagram Generation
- Detects architectural pattern (Web, API, Microservices, etc.)
- Generates Mermaid diagrams for visual representation
- Creates ASCII architecture diagrams
- Shows data flow and component relationships

### 5. Report Compilation
- Combines all information into a markdown report
- Includes links to original resources
- Organizes content with learning path guidance
- Provides actionable getting started instructions

## 🎓 For Learners

This tool helps you understand projects without reading all the code:

1. **Read the Generated Overview** - Understand what the project does
2. **Study the Tech Stack Section** - Learn what technologies are used
3. **Review the Architecture** - See how components work together
4. **Follow Getting Started** - Set up the project locally
5. **Explore Step by Step** - Dive into code with this context
6. **Refer to Learning Resources** - Use recommended tutorials

## 🤖 LLM Models Used

- **Claude** (Default): `claude-3-5-sonnet-20241022` - Fast, accurate documentation
- **OpenAI**: `gpt-3.5-turbo` - Alternative option if using OpenAI

Both models are optimized for code analysis and explanation generation.

## 📊 Supported Repository Types

Works best with:
- Web applications (Frontend + Backend)
- REST APIs
- Python projects
- Node.js projects
- Monorepos
- Microservices
- Open-source libraries

## ⚙️ Advanced Configuration

### Modify Analysis Depth

Edit `src/config.py`:
```python
MAX_FILES_TO_ANALYZE = 100      # Increase for deeper analysis
MAX_FILE_SIZE = 100000          # Increase to read larger files
```

### Change Output Language

In `.env`:
```env
DOCUMENTATION_LANGUAGE=es       # Spanish
DOCUMENTATION_LANGUAGE=fr       # French
DOCUMENTATION_LANGUAGE=de       # German
```

## 🔍 Troubleshooting

### "GITHUB_TOKEN is required"
- Make sure `.env` file exists in project root
- Set `GITHUB_TOKEN` from https://github.com/settings/tokens

### "Repository not found"
- Verify GitHub URL is correct and repository is public
- Check your GitHub token has access

### "API rate limit exceeded"
- GitHub and LLM APIs have rate limits
- Wait before making next request
- Consider upgrading to paid tiers for higher limits

### "Invalid LLM provider"
- `LLM_PROVIDER` must be `claude` or `openai`
- Ensure correct API key is set for chosen provider

## 🚀 Performance Tips

- Repositories with many files may take longer to analyze
- First run will take longer (API calls are slower)
- Subsequent analyses are faster
- Keep `MAX_FILES_TO_ANALYZE` reasonable to control costs

## 📝 Example Output

The generated report includes:

```markdown
# React - Developer Documentation

## Project Overview
React is a JavaScript library for building user interfaces with reusable components...

## Tech Stack
- JavaScript/TypeScript
- JSX
- Webpack
- Jest
- Babel

## Architecture
[Mermaid Diagram showing component hierarchy]

## Getting Started
1. Clone the repository
2. Install dependencies with npm install
3. Run development server...

## Learning Resources
- Official React Documentation
- React Hooks Tutorial
- Component Patterns Guide
...
```

## 🤝 Contributing

Want to improve GitHub Summarizer? 

- Add support for more languages
- Improve architecture detection
- Add new diagram types
- Enhance documentation generation

## 📄 License

MIT License - Feel free to use and modify

## 🆘 Support

If you encounter issues:
1. Check troubleshooting section above
2. Verify API keys are correct
3. Ensure Python 3.8+ is installed
4. Check that dependencies are installed

## 🌟 Future Enhancements

Planned features:
- Web UI for easier interaction
- Multi-repository analysis
- Custom documentation templates
- Export to PDF, HTML, Docx
- Interactive architecture visualizer
- Code quality analysis
- Security vulnerability detection
- Database schema visualization
- API endpoint documentation

## 📚 Learning Resources

- GitHub REST API: https://docs.github.com/en/rest
- Claude API: https://docs.anthropic.com
- OpenAI API: https://platform.openai.com/docs
- Mermaid Diagrams: https://mermaid.js.org

---

**Happy Learning! 🎓**

*Transform any GitHub repository into a learner-friendly guide in seconds.*
