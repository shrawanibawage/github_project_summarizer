#!/usr/bin/env python3
"""
GitHub Repository Summarizer - Gen AI System

This tool analyzes GitHub repositories and generates comprehensive documentation
including architecture diagrams, tech stack analysis, and learning-friendly guides.

Usage:
    python main.py <github-url>
    
Example:
    python main.py https://github.com/facebook/react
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


def main():
    """Main entry point"""
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"❌ Configuration Error: {str(e)}")
        print("\nPlease set up your .env file with required API keys.")
        print("Copy .env.example to .env and fill in your API keys.")
        return 1
    
    # Get GitHub URL from command line
    if len(sys.argv) < 2:
        print("GitHub Repository Summarizer")
        print("=" * 50)
        print("\nUsage: python main.py <github-url>")
        print("\nExample: python main.py https://github.com/facebook/react")
        print("\nThis tool will generate:")
        print("  📖 Comprehensive documentation")
        print("  🏗️  Architecture diagrams")
        print("  🛠️  Tech stack analysis")
        print("  📚 Learning resources")
        return 1
    
    github_url = sys.argv[1]
    
    print("\n" + "=" * 60)
    print("🚀 GitHub Repository Summarizer")
    print("=" * 60)
    print(f"\n📍 Repository: {github_url}")
    
    try:
        # Step 1: Analyze Repository
        print("\n⏳ Step 1: Analyzing repository...")
        analyzer = GitHubAnalyzer(Config.GITHUB_TOKEN)
        repo_analysis = analyzer.analyze_repository(github_url)
        print(f"✅ Repository analyzed: {repo_analysis['name']}")
        
        # Step 2: Generate Documentation
        print("\n⏳ Step 2: Generating documentation...")
        doc_generator = DocumentationGenerator()
        documentation = doc_generator.generate_documentation(repo_analysis)
        print("✅ Documentation generated")
        
        # Step 3: Generate Architecture Diagrams
        print("\n⏳ Step 3: Creating architecture diagrams...")
        diagram_generator = ArchitectureDiagramGenerator(Config.OUTPUT_DIR)
        diagrams = diagram_generator.generate_diagram(repo_analysis, repo_analysis['name'])
        print("✅ Architecture diagrams created")
        
        # Step 4: Generate Final Report
        print("\n⏳ Step 4: Compiling final report...")
        report_generator = ReportGenerator(Config.OUTPUT_DIR)
        report_path = report_generator.generate_report(
            repo_analysis,
            documentation,
            diagrams,
            repo_analysis['name']
        )
        print(f"✅ Report generated: {report_path}")
        
        # Summary
        print("\n" + "=" * 60)
        print("✨ Summary")
        print("=" * 60)
        print(f"Repository: {repo_analysis['name']}")
        print(f"Language: {repo_analysis['language']}")
        print(f"Tech Stack: {', '.join(repo_analysis.get('tech_stack', []))}")
        print(f"\nGenerated Files:")
        print(f"  📄 Report: {report_path}")
        print(f"  📊 Mermaid Diagram: {diagrams.get('mermaid')}")
        print(f"  📋 Text Diagram: {diagrams.get('text')}")
        print(f"\n📂 All outputs saved to: {os.path.abspath(Config.OUTPUT_DIR)}")
        print("\n" + "=" * 60)
        
        return 0
        
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
