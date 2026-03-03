import json
from typing import Dict, Optional
from config import Config

class DocumentationGenerator:
    """Generates comprehensive documentation using LLM APIs"""
    
    def __init__(self, llm_provider: str = None):
        self.provider = llm_provider or Config.LLM_PROVIDER
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize the LLM provider"""
        if self.provider == "claude":
            from anthropic import Anthropic
            self.client = Anthropic()
            self.api_key = Config.ANTHROPIC_API_KEY
        elif self.provider == "openai":
            import openai
            openai.api_key = Config.OPENAI_API_KEY
            self.client = openai.OpenAI()
        else:
            raise ValueError(f"Unknown LLM provider: {self.provider}")
    
    def generate_documentation(self, repo_analysis: Dict) -> Dict:
        """
        Generate comprehensive documentation from repository analysis
        
        Args:
            repo_analysis: Dictionary from GitHubAnalyzer
        
        Returns:
            Dictionary containing documentation sections
        """
        documentation = {
            "overview": self._generate_overview(repo_analysis),
            "purpose_and_goals": self._generate_purpose(repo_analysis),
            "tech_stack": self._generate_tech_stack_doc(repo_analysis),
            "key_features": self._generate_features(repo_analysis),
            "architecture": self._generate_architecture_description(repo_analysis),
            "dependencies": repo_analysis.get("dependencies", {}),
            "getting_started": self._generate_getting_started(repo_analysis),
            "learning_resources": self._generate_learning_resources(repo_analysis),
        }
        
        return documentation
    
    def _generate_overview(self, repo_analysis: Dict) -> str:
        """Generate project overview"""
        prompt = f"""Based on the following GitHub repository information, provide a clear, concise overview 
        of what this project does in 2-3 paragraphs suitable for learners:

        Project Name: {repo_analysis.get('name', 'Unknown')}
        Description: {repo_analysis.get('description', 'No description')}
        Language: {repo_analysis.get('language', 'Unknown')}
        Topics: {', '.join(repo_analysis.get('topics', []))}
        README Preview: {repo_analysis.get('references', {}).get('readme', '')[:1000]}

        Provide a clear, beginner-friendly overview that explains:
        1. What the project does
        2. Who might use it
        3. The main problems it solves
        """
        
        return self._call_llm(prompt)
    
    def _generate_purpose(self, repo_analysis: Dict) -> str:
        """Generate purpose and goals description"""
        prompt = f"""Based on the project details below, explain the purpose and goals in simple terms for learners.
        
        Project: {repo_analysis.get('name')}
        Description: {repo_analysis.get('description')}
        Tech Stack: {', '.join(repo_analysis.get('tech_stack', []))}
        
        Explain:
        1. Why was this project created?
        2. What problems does it solve?
        3. Who are the target users?
        """
        
        return self._call_llm(prompt)
    
    def _generate_tech_stack_doc(self, repo_analysis: Dict) -> Dict:
        """Generate detailed tech stack documentation"""
        tech_stack = repo_analysis.get('tech_stack', [])
        
        prompt = f"""For a learner trying to understand this project, explain each technology used:
        
        Technologies: {', '.join(tech_stack)}
        
        For each technology:
        1. What does it do?
        2. Why is it used in this project?
        3. Key concepts a learner should understand
        
        Keep explanations brief and beginner-friendly.
        """
        
        explanation = self._call_llm(prompt)
        
        return {
            "technologies": tech_stack,
            "explanation": explanation
        }
    
    def _generate_features(self, repo_analysis: Dict) -> str:
        """Generate key features description"""
        prompt = f"""Based on the project information, list and briefly explain the key features:
        
        Project: {repo_analysis.get('name')}
        Description: {repo_analysis.get('description')}
        Tech Stack: {', '.join(repo_analysis.get('tech_stack', []))}
        
        Provide a numbered list of 5-10 key features with brief explanations suitable for learners.
        Focus on what users can do with this project.
        """
        
        return self._call_llm(prompt)
    
    def _generate_architecture_description(self, repo_analysis: Dict) -> str:
        """Generate architecture description"""
        file_structure = json.dumps(repo_analysis.get('file_structure', {}), indent=2)[:1000]
        
        prompt = f"""Based on the project structure and technologies, describe the architecture:
        
        Project: {repo_analysis.get('name')}
        Tech Stack: {', '.join(repo_analysis.get('tech_stack', []))}
        File Structure Preview:
        {file_structure}
        
        Describe:
        1. The overall architecture pattern (if identifiable)
        2. Main components and their purposes
        3. How data flows through the system
        4. Key layers or modules
        
        Keep it simple for learners who might be new to these technologies.
        """
        
        return self._call_llm(prompt)
    
    def _generate_getting_started(self, repo_analysis: Dict) -> str:
        """Generate getting started guide"""
        key_files = repo_analysis.get('key_files', {})
        
        prompt = f"""Create a simple getting started guide for a learner:
        
        Project: {repo_analysis.get('name')}
        Tech Stack: {', '.join(repo_analysis.get('tech_stack', []))}
        Dependencies: {json.dumps(repo_analysis.get('dependencies', {}), indent=2)[:500]}
        
        Provide step-by-step instructions for:
        1. Setting up the development environment
        2. Installing dependencies
        3. Running the project locally
        4. Understanding the folder structure
        
        Assume the learner is new to these technologies.
        """
        
        return self._call_llm(prompt)
    
    def _generate_learning_resources(self, repo_analysis: Dict) -> Dict:
        """Generate recommended learning resources"""
        tech_stack = repo_analysis.get('tech_stack', [])
        
        prompt = f"""For someone learning about this project tech stack, recommend key learning resources:
        
        Technologies: {', '.join(tech_stack)}
        
        Provide resource recommendations for:
        1. Core language/framework documentation
        2. Key concepts and tutorials
        3. Related projects for learning
        4. Best practices and patterns
        
        Format as a structured list with links where possible.
        """
        
        resources = self._call_llm(prompt)
        
        return {
            "tech_resources": resources,
            "recommended_reading": "Official documentation and community tutorials for each tech stack component"
        }
    
    def _call_llm(self, prompt: str) -> str:
        """Make API call to LLM"""
        try:
            if self.provider == "claude":
                response = self.client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=1024,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )
                return response.content[0].text
            
            elif self.provider == "openai":
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    max_tokens=1024,
                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                )
                return response.choices[0].message.content
        
        except Exception as e:
            return f"Error generating documentation: {str(e)}"
