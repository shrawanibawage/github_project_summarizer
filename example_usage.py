"""
Example: How to Use GitHub Summarizer

This file demonstrates how to use the GitHub Summarizer system programmatically
instead of just from the command line.
"""

import sys
import os
from pathlib import Path

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.config import Config
from src.github_analyzer import GitHubAnalyzer
from src.documentation_generator import DocumentationGenerator
from src.architecture_diagram_generator import ArchitectureDiagramGenerator
from src.report_generator import ReportGenerator


def summarize_repository(github_url: str, output_dir: str = None):
    """
    Analyze a GitHub repository and generate documentation
    
    Args:
        github_url: Full GitHub repository URL
        output_dir: Optional custom output directory
    
    Returns:
        Dictionary with paths to generated files
    """
    
    # Use custom output directory if provided
    if output_dir:
        Config.OUTPUT_DIR = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    # Validate config
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration Error: {e}")
        return None
    
    print(f"Analyzing: {github_url}")
    
    # Step 1: Analyze Repository
    analyzer = GitHubAnalyzer(Config.GITHUB_TOKEN)
    repo_analysis = analyzer.analyze_repository(github_url)
    print(f"✓ Analyzed {repo_analysis['name']}")
    
    # Step 2: Generate Documentation
    doc_generator = DocumentationGenerator()
    documentation = doc_generator.generate_documentation(repo_analysis)
    print("✓ Documentation generated")
    
    # Step 3: Generate Architecture Diagrams
    diagram_generator = ArchitectureDiagramGenerator(Config.OUTPUT_DIR)
    diagrams = diagram_generator.generate_diagram(repo_analysis, repo_analysis['name'])
    print("✓ Diagrams generated")
    
    # Step 4: Generate Final Report
    report_generator = ReportGenerator(Config.OUTPUT_DIR)
    report_path = report_generator.generate_report(
        repo_analysis,
        documentation,
        diagrams,
        repo_analysis['name']
    )
    print(f"✓ Report created: {report_path}")
    
    return {
        'report': report_path,
        'mermaid_diagram': diagrams.get('mermaid'),
        'text_diagram': diagrams.get('text'),
        'analysis': repo_analysis,
        'documentation': documentation
    }


# Example Usage
if __name__ == "__main__":
    # Example repositories to analyze
    repositories = [
        "https://github.com/facebook/react",
        "https://github.com/torvalds/linux",
        "https://github.com/django/django",
    ]
    
    print("GitHub Repository Summarizer - Example Script")
    print("=" * 50)
    print("\nThis demonstrates programmatic usage of the library.")
    print("Uncomment a repository below to analyze it.\n")
    
    # Analyze first repository
    repo_url = repositories[0]
    print(f"Analyzing: {repo_url}")
    
    result = summarize_repository(repo_url)
    
    if result:
        print("\n" + "=" * 50)
        print("Generated Files:")
        print(f"  Report: {result['report']}")
        print(f"  Mermaid: {result['mermaid_diagram']}")
        print(f"  Text: {result['text_diagram']}")
