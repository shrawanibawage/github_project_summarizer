import os
import json
from typing import Dict, List, Optional
from github import Github
from collections import defaultdict
from config import Config

class GitHubAnalyzer:
    """Analyzes GitHub repositories to extract code structure and metadata"""
    
    def __init__(self, github_token: str):
        self.github = Github(github_token)
        self.repo_data = {}
        
        # Tech stack detection patterns
        self.tech_stack_patterns = {
            "Python": ["requirements.txt", "setup.py", "Pipfile", "pyproject.toml", "*.py"],
            "JavaScript/Node.js": ["package.json", "*.js", "*.jsx", "node_modules"],
            "TypeScript": ["tsconfig.json", "*.ts", "*.tsx"],
            "React": ["react", "jsx", "tsx"],
            "Vue.js": ["vue.config.js", "*.vue"],
            "Angular": ["angular.json", "*.ng.ts"],
            "Django": ["manage.py", "settings.py"],
            "FastAPI": ["from fastapi", "app.py", "main.py"],
            "Flask": ["from flask"],
            "Docker": ["Dockerfile", "docker-compose.yml"],
            "Kubernetes": ["*.yaml", "*.yml", "k8s"],
            "PostgreSQL": ["psycopg2", "postgres"],
            "MongoDB": ["pymongo", "mongoose"],
            "Redis": ["redis", "cache"],
            "GraphQL": ["graphql", "apollo"],
            "REST API": ["@app.route", "@router", "endpoint"],
        }
    
    def analyze_repository(self, github_url: str) -> Dict:
        """
        Analyze a GitHub repository and extract relevant information
        
        Args:
            github_url: GitHub repository URL (e.g., https://github.com/owner/repo)
        
        Returns:
            Dictionary containing repository analysis
        """
        try:
            repo = self._get_repo(github_url)
            
            self.repo_data = {
                "name": repo.name,
                "description": repo.description or "No description provided",
                "url": repo.html_url,
                "owner": repo.owner.login,
                "stars": repo.stargazers_count,
                "forks": repo.forks_count,
                "language": repo.language or "Unknown",
                "topics": repo.topics or [],
                "created_at": str(repo.created_at),
                "updated_at": str(repo.updated_at),
                "license": repo.license.name if repo.license else None,
            }
            
            # Extract file structure and content
            self.repo_data["file_structure"] = self._get_repo_structure(repo)
            self.repo_data["key_files"] = self._extract_key_files(repo)
            self.repo_data["tech_stack"] = self._detect_tech_stack(repo)
            self.repo_data["dependencies"] = self._extract_dependencies(repo)
            self.repo_data["references"] = self._extract_references(repo)
            
            return self.repo_data
            
        except Exception as e:
            raise Exception(f"Error analyzing repository: {str(e)}")
    
    def _get_repo(self, github_url: str):
        """Extract owner/repo from URL and get repository object"""
        # Handle various URL formats
        github_url = github_url.strip().rstrip("/")
        parts = github_url.split("/")
        
        owner = parts[-2]
        repo_name = parts[-1].replace(".git", "")
        
        return self.github.get_user(owner).get_repo(repo_name)
    
    def _get_repo_structure(self, repo, path: str = "", depth: int = 0, max_depth: int = 3) -> Dict:
        """Recursively get repository file structure"""
        if depth > max_depth:
            return {}
        
        try:
            structure = {}
            contents = repo.get_contents(path) if path else repo.get_contents("")
            
            if not isinstance(contents, list):
                contents = [contents]
            
            for item in contents[:30]:  # Limit to avoid excessive API calls
                if item.type == "dir":
                    structure[item.name] = self._get_repo_structure(repo, item.path, depth + 1, max_depth)
                else:
                    structure[item.name] = {
                        "type": "file",
                        "size": item.size,
                        "path": item.path
                    }
            
            return structure
        except Exception as e:
            return {"error": str(e)}
    
    def _extract_key_files(self, repo) -> Dict[str, str]:
        """Extract content of important configuration files"""
        key_files = [
            "README.md",
            "package.json",
            "requirements.txt",
            "Dockerfile",
            "docker-compose.yml",
            "setup.py",
            "pyproject.toml",
            "tsconfig.json",
            "jest.config.js",
            "go.mod",
            ".github/workflows",
        ]
        
        extracted_files = {}
        
        for file_name in key_files:
            try:
                if file_name.endswith("/"):  # For directories
                    continue
                
                file_content = repo.get_contents(file_name)
                if file_content.size < Config.MAX_FILE_SIZE:
                    extracted_files[file_name] = file_content.decoded_content.decode('utf-8')
            except:
                pass
        
        return extracted_files
    
    def _detect_tech_stack(self, repo) -> List[str]:
        """Detect technology stack used in the project"""
        tech_stack = set()
        
        # Check for key files and languages
        try:
            contents = repo.get_contents("")
            file_names = [item.name.lower() for item in contents if item.type == "file"]
            
            for tech, patterns in self.tech_stack_patterns.items():
                for pattern in patterns:
                    if any(pattern.lower() in file_name for file_name in file_names):
                        tech_stack.add(tech)
                        break
            
            # Add primary language if detected
            if repo.language:
                tech_stack.add(repo.language)
            
            # Check package.json for frameworks
            if "package.json" in file_names:
                try:
                    pkg_content = repo.get_contents("package.json")
                    pkg_data = json.loads(pkg_content.decoded_content.decode('utf-8'))
                    dependencies = {**pkg_data.get("dependencies", {}), **pkg_data.get("devDependencies", {})}
                    
                    for dep in dependencies:
                        if "react" in dep:
                            tech_stack.add("React")
                        elif "vue" in dep:
                            tech_stack.add("Vue.js")
                        elif "angular" in dep:
                            tech_stack.add("Angular")
                        elif "express" in dep:
                            tech_stack.add("Express.js")
                        elif "next" in dep:
                            tech_stack.add("Next.js")
                except:
                    pass
            
        except:
            pass
        
        return sorted(list(tech_stack))
    
    def _extract_dependencies(self, repo) -> Dict[str, List[str]]:
        """Extract dependencies from configuration files"""
        dependencies = defaultdict(list)
        
        try:
            # Python dependencies
            if "requirements.txt" in [item.name for item in repo.get_contents("")]:
                reqs = repo.get_contents("requirements.txt")
                if reqs.size < Config.MAX_FILE_SIZE:
                    content = reqs.decoded_content.decode('utf-8')
                    dependencies["Python"] = [line.strip() for line in content.split('\n') if line.strip() and not line.startswith('#')]
        except:
            pass
        
        try:
            # Node.js dependencies
            if "package.json" in [item.name for item in repo.get_contents("")]:
                pkg = repo.get_contents("package.json")
                pkg_data = json.loads(pkg.decoded_content.decode('utf-8'))
                dependencies["Node.js"] = list(pkg_data.get("dependencies", {}).keys())[:20]
        except:
            pass
        
        return dict(dependencies)
    
    def _extract_references(self, repo) -> Dict:
        """Extract references, links, and documentation references"""
        references = {
            "readme": None,
            "documentation_links": [],
            "external_links": []
        }
        
        try:
            # Extract README
            readme = repo.get_contents("README.md")
            references["readme"] = readme.decoded_content.decode('utf-8')[:2000]  # First 2000 chars
        except:
            pass
        
        return references
    
    def get_analysis(self) -> Dict:
        """Return the current repository analysis"""
        return self.repo_data
