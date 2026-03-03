import json
import os
from datetime import datetime
from typing import Dict
from pathlib import Path

class ReportGenerator:
    """Generates final markdown report with all documentation"""
    
    def __init__(self, output_dir: str = "./outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_report(self, 
                       repo_analysis: Dict, 
                       documentation: Dict, 
                       diagrams: Dict,
                       project_name: str) -> str:
        """
        Generate comprehensive markdown report
        
        Args:
            repo_analysis: From GitHubAnalyzer
            documentation: From DocumentationGenerator
            diagrams: From ArchitectureDiagramGenerator
            project_name: Name for the report
        
        Returns:
            Path to generated report file
        """
        
        markdown_content = self._build_markdown(repo_analysis, documentation, diagrams)
        
        # Save report
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"{project_name.replace('/', '_')}_documentation_{timestamp}.md"
        report_path = os.path.join(self.output_dir, report_filename)
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        return report_path
    
    def _build_markdown(self, repo_analysis: Dict, documentation: Dict, diagrams: Dict) -> str:
        """Build complete markdown report"""
        
        md = f"""# {repo_analysis.get('name', 'Project')} - Developer Documentation

**Generated:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}  
**Source Repository:** [{repo_analysis.get('url')}]({repo_analysis.get('url')})  
**Owner:** {repo_analysis.get('owner')}  
**Stars:** ⭐ {repo_analysis.get('stars', 0)} | **Forks:** 🔂 {repo_analysis.get('forks', 0)}

---

## 📋 Table of Contents

1. [Project Overview](#overview)
2. [Purpose & Goals](#purpose)
3. [Tech Stack](#tech-stack)
4. [Key Features](#features)
5. [Architecture](#architecture)
6. [Getting Started](#getting-started)
7. [Project Structure](#structure)
8. [Dependencies](#dependencies)
9. [Learning Resources](#resources)
10. [Additional Information](#info)

---

## <a id="overview"></a>📖 Project Overview

{documentation.get('overview', 'Overview not available')}

**Project Description:** {repo_analysis.get('description', 'No description')}

**Primary Language:** {repo_analysis.get('language', 'Unknown')}

**Topics:** {', '.join(repo_analysis.get('topics', ['Not specified'])) or 'None'}

---

## <a id="purpose"></a>🎯 Purpose & Goals

{documentation.get('purpose_and_goals', 'Purpose information not available')}

---

## <a id="tech-stack"></a>🛠️ Technology Stack

**Technologies Used:**
"""
        
        tech_stack_doc = documentation.get('tech_stack', {})
        tech_list = tech_stack_doc.get('technologies', [])
        
        for tech in tech_list:
            md += f"- {tech}\n"
        
        if tech_stack_doc.get('explanation'):
            md += f"""

**Technology Explanation:**

{tech_stack_doc.get('explanation')}
"""
        
        md += f"""

---

## <a id="features"></a>✨ Key Features

{documentation.get('key_features', 'Features not available')}

---

## <a id="architecture"></a>🏗️ Architecture

### Architecture Diagram

The project follows this architectural pattern:

```mermaid
{self._read_mermaid_diagram(diagrams.get('mermaid'))}
```

### Architecture Description

{documentation.get('architecture', 'Architecture description not available')}

### Component Overview

{self._read_text_diagram(diagrams.get('text'))}

---

## <a id="getting-started"></a>🚀 Getting Started

{documentation.get('getting_started', 'Getting started guide not available')}

---

## <a id="structure"></a>📁 Project Structure

"""
        
        # Add file structure
        file_structure = repo_analysis.get('file_structure', {})
        if file_structure:
            md += "```\n"
            md += self._format_file_tree(file_structure, "", 0, 3)
            md += "\n```\n"
        else:
            md += "*(Structure not available)*\n"
        
        md += f"""

---

## <a id="dependencies"></a>📦 Dependencies

"""
        
        dependencies = repo_analysis.get('dependencies', {})
        if dependencies:
            for dep_type, deps in dependencies.items():
                md += f"### {dep_type}\n"
                if isinstance(deps, list):
                    for dep in deps[:15]:  # Limit to first 15
                        md += f"- `{dep}`\n"
                    if len(deps) > 15:
                        md += f"- *and {len(deps) - 15} more dependencies*\n"
                md += "\n"
        else:
            md += "*No dependencies found*\n"
        
        md += f"""

---

## <a id="resources"></a>📚 Learning Resources

"""
        
        resources = documentation.get('learning_resources', {})
        tech_resources = resources.get('tech_resources', '')
        
        if tech_resources:
            md += f"""### Recommended Learning Resources

{tech_resources}

"""
        
        md += f"""

### Key Concepts for Learners

1. **Main Technologies** - Understand each technology in the stack before diving into the code
2. **Data Flow** - Trace how data moves through different layers of the application
3. **Component Interaction** - Study how different modules communicate with each other
4. **Design Patterns** - Identify patterns used in the codebase (MVC, REST, etc.)
5. **Configuration Files** - Review configuration files to understand project setup

---

## <a id="info"></a>ℹ️ Additional Information

**Repository:** {repo_analysis.get('url')}

**License:** {repo_analysis.get('license') or 'Not specified'}

**Created:** {repo_analysis.get('created_at')}

**Last Updated:** {repo_analysis.get('updated_at')}

---

## 💡 Quick Learning Tips

For learners approaching this project:

1. **Start with the README** - Get the big picture first
2. **Understand the Tech Stack** - Learn about each technology being used
3. **Study the Architecture** - See how components work together
4. **Explore Key Files** - Look at configuration files first (package.json, requirements.txt, etc.)
5. **Trace Data Flow** - Follow how data moves through the application
6. **Read Key Modules** - Start with entry points and main modules
7. **Run the Project** - Set it up locally and see it in action
8. **Refer to Documentation** - Check official docs for libraries and frameworks

---

*This documentation was automatically generated using GitHub Summarizer - Gen AI System*
*Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}*
"""
        
        return md
    
    def _read_mermaid_diagram(self, filepath: str) -> str:
        """Read mermaid diagram content"""
        try:
            if filepath and os.path.exists(filepath):
                with open(filepath, 'r') as f:
                    return f.read().strip()
        except:
            pass
        
        return "graph TB\n  A[Architecture Diagram]\n  B[Unavailable]\n  A --> B"
    
    def _read_text_diagram(self, filepath: str) -> str:
        """Read text diagram content"""
        try:
            if filepath and os.path.exists(filepath):
                with open(filepath, 'r') as f:
                    content = f.read()
                    # Wrap in code block
                    return f"```\n{content}\n```"
        except:
            pass
        
        return "Text diagram not available"
    
    def _format_file_tree(self, tree: Dict, prefix: str = "", depth: int = 0, max_depth: int = 3) -> str:
        """Recursively format file tree for display"""
        if depth >= max_depth or not tree:
            return ""
        
        lines = []
        items = sorted(tree.items())
        
        for i, (name, content) in enumerate(items):
            is_last = i == len(items) - 1
            current_prefix = "└── " if is_last else "├── "
            lines.append(f"{prefix}{current_prefix}{name}")
            
            if isinstance(content, dict) and content.get('type') != 'file':
                next_prefix = prefix + ("    " if is_last else "│   ")
                lines.append(self._format_file_tree(content, next_prefix, depth + 1, max_depth))
        
        return "\n".join(filter(None, lines))
