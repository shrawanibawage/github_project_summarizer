import os
from typing import Dict, List
from pathlib import Path

class ArchitectureDiagramGenerator:
    """Generates architecture diagrams from repository analysis"""
    
    def __init__(self, output_dir: str = "./outputs"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_diagram(self, repo_analysis: Dict, project_name: str) -> Dict:
        """
        Generate architecture diagrams in multiple formats
        
        Args:
            repo_analysis: Repository analysis from GitHubAnalyzer
            project_name: Name of the project
        
        Returns:
            Dictionary with paths to generated diagrams
        """
        diagrams = {}
        
        # Generate Mermaid diagram
        mermaid_content = self._generate_mermaid_diagram(repo_analysis)
        mermaid_path = self._save_mermaid_diagram(mermaid_content, project_name)
        diagrams["mermaid"] = mermaid_path
        
        # Generate text-based component diagram
        text_diagram = self._generate_text_diagram(repo_analysis)
        text_path = self._save_text_diagram(text_diagram, project_name)
        diagrams["text"] = text_path
        
        return diagrams
    
    def _generate_mermaid_diagram(self, repo_analysis: Dict) -> str:
        """Generate Mermaid diagram based on tech stack and structure"""
        tech_stack = repo_analysis.get('tech_stack', [])
        language = repo_analysis.get('language', 'Unknown')
        
        # Detect architecture type based on tech stack
        is_fullstack = any(fw in tech_stack for fw in ['React', 'Vue.js', 'Angular', 'Next.js']) and \
                      any(fw in tech_stack for fw in ['Django', 'FastAPI', 'Flask', 'Express.js'])
        is_microservices = 'Docker' in tech_stack or 'Kubernetes' in tech_stack
        is_api = 'FastAPI' in tech_stack or 'Express.js' in tech_stack or 'Flask' in tech_stack
        
        # Build diagram based on architecture type
        if is_fullstack:
            diagram = self._generate_fullstack_diagram(tech_stack)
        elif is_microservices:
            diagram = self._generate_microservices_diagram(tech_stack)
        elif is_api:
            diagram = self._generate_api_diagram(tech_stack)
        else:
            diagram = self._generate_generic_diagram(tech_stack)
        
        return diagram
    
    def _generate_fullstack_diagram(self, tech_stack: List[str]) -> str:
        """Generate full-stack application diagram"""
        frontend_frameworks = [t for t in tech_stack if t in ['React', 'Vue.js', 'Angular', 'Next.js']]
        backend_frameworks = [t for t in tech_stack if t in ['Django', 'FastAPI', 'Flask', 'Express.js']]
        databases = [t for t in tech_stack if t in ['PostgreSQL', 'MongoDB', 'Redis']]
        
        mermaid = """graph TB
    Client["Client Browser"]
    UI["User Interface<br/>"""
        if frontend_frameworks:
            mermaid += f"({frontend_frameworks[0]})"
        else:
            mermaid += "(Frontend Framework)"
        
        mermaid += """]
    API["API Layer<br/>"""
        if backend_frameworks:
            mermaid += f"({backend_frameworks[0]})"
        else:
            mermaid += "(Backend Framework)"
        
        mermaid += """]
    DB["Database<br/>"""
        if databases:
            mermaid += f"({databases[0]})"
        else:
            mermaid += "(Data Store)"
        
        mermaid += """]
    Cache["Cache Layer<br/>(Redis)"]
    
    Client -->|HTTP/WebSocket| UI
    UI -->|API Requests| API
    API -->|Query/Mutation| DB
    API -->|Cache| Cache
    
    style Client fill:#e1f5ff
    style UI fill:#c8e6c9
    style API fill:#fff9c4
    style DB fill:#ffccbc
    style Cache fill:#f8bbd0
"""
        return mermaid
    
    def _generate_microservices_diagram(self, tech_stack: List[str]) -> str:
        """Generate microservices architecture diagram"""
        mermaid = """graph TB
    Client["Client Application"]
    LB["Load Balancer"]
    Gateway["API Gateway"]
    
    Service1["Service 1"]
    Service2["Service 2"]
    Service3["Service 3"]
    
    DB1["Database 1"]
    DB2["Database 2"]
    MessageQueue["Message Queue"]
    
    Client -->|Request| LB
    LB -->|Route| Gateway
    Gateway -->|Distribute| Service1
    Gateway -->|Distribute| Service2
    Gateway -->|Distribute| Service3
    
    Service1 -->|Persist| DB1
    Service2 -->|Persist| DB2
    Service1 -->|Publish| MessageQueue
    Service2 -->|Subscribe| MessageQueue
    Service3 -->|Subscribe| MessageQueue
    
    style Client fill:#e1f5ff
    style LB fill:#fff9c4
    style Gateway fill:#c8e6c9
    style Service1 fill:#ffccbc
    style Service2 fill:#ffccbc
    style Service3 fill:#ffccbc
"""
        return mermaid
    
    def _generate_api_diagram(self, tech_stack: List[str]) -> str:
        """Generate REST API diagram"""
        mermaid = """graph TB
    Client["API Clients<br/>(Web, Mobile, etc)"]
    Router["Router/Middleware"]
    Controller["Controllers<br/>(Business Logic)"]
    Service["Services<br/>(Data Processing)"]
    Database["Database"]
    Cache["Cache"]
    
    Client -->|HTTP Request| Router
    Router -->|Route| Controller
    Controller -->|Execute| Service
    Service -->|Query| Database
    Service -->|Cache Check| Cache
    Service -->|Response| Controller
    Controller -->|Return| Client
    
    style Client fill:#e1f5ff
    style Router fill:#c8e6c9
    style Controller fill:#fff9c4
    style Service fill:#ffccbc
    style Database fill:#f8bbd0
    style Cache fill:#b2dfdb
"""
        return mermaid
    
    def _generate_generic_diagram(self, tech_stack: List[str]) -> str:
        """Generate generic application diagram"""
        mermaid = """graph TB
    Input["User Input"]
    Process["Application<br/>Processing"]
    Storage["Data Storage"]
    Output["Output/Display"]
    
    Input -->|Process| Process
    Process -->|Store| Storage
    Process -->|Display| Output
    Storage -->|Retrieve| Process
    
    style Input fill:#e1f5ff
    style Process fill:#c8e6c9
    style Storage fill:#fff9c4
    style Output fill:#ffccbc
"""
        return mermaid
    
    def _generate_text_diagram(self, repo_analysis: Dict) -> str:
        """Generate text-based component diagram"""
        tech_stack = repo_analysis.get('tech_stack', [])
        
        diagram = f"""
╔══════════════════════════════════════════════════════════════╗
║              {repo_analysis.get('name', 'Project').upper()} - ARCHITECTURE OVERVIEW
╚══════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────┐
│ PRIMARY TECHNOLOGIES                                         │
├─────────────────────────────────────────────────────────────┤
"""
        for i, tech in enumerate(tech_stack, 1):
            diagram += f"│ {i:2d}. {tech:<55} │\n"
        
        diagram += """├─────────────────────────────────────────────────────────────┤
│ COMPONENT LAYERS                                            │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │           PRESENTATION LAYER                         │   │
│  │  (User Interface, Web/Mobile Clients)                │   │
│  └────────────────────┬─────────────────────────────────┘   │
│                       │                                      │
│  ┌────────────────────▼─────────────────────────────────┐   │
│  │           APPLICATION LAYER                          │   │
│  │  (Business Logic, APIs, Controllers)                │   │
│  └────────────────────┬─────────────────────────────────┘   │
│                       │                                      │
│  ┌────────────────────▼─────────────────────────────────┐   │
│  │           DATA ACCESS LAYER                          │   │
│  │  (Repositories, Services, ORM)                       │   │
│  └────────────────────┬─────────────────────────────────┘   │
│                       │                                      │
│  ┌────────────────────▼─────────────────────────────────┐   │
│  │           PERSISTENCE LAYER                          │   │
│  │  (Databases, Caches, Storage)                        │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ DATA FLOW                                                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  1. User interacts with Presentation Layer                  │
│  2. Request routed to Application Layer                     │
│  3. Business logic processes request                        │
│  4. Data Access Layer queries persistence layer             │
│  5. Results returned through layers                         │
│  6. Response sent to user                                   │
│                                                              │
└─────────────────────────────────────────────────────────────┘
"""
        return diagram
    
    def _save_mermaid_diagram(self, mermaid_content: str, project_name: str) -> str:
        """Save Mermaid diagram to file"""
        filename = f"{project_name}_architecture_mermaid.mmd"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w') as f:
            f.write(mermaid_content)
        
        return filepath
    
    def _save_text_diagram(self, text_diagram: str, project_name: str) -> str:
        """Save text diagram to file"""
        filename = f"{project_name}_architecture_text.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w') as f:
            f.write(text_diagram)
        
        return filepath
