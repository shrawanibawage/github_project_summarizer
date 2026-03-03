import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration manager for GitHub Summarizer"""
    
    # GitHub API
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
    
    # LLM Configuration
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "claude").lower()
    
    # Output
    OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./outputs")
    DOCUMENTATION_LANGUAGE = os.getenv("DOCUMENTATION_LANGUAGE", "en")
    
    # Timeouts and retries
    GITHUB_API_TIMEOUT = 30
    LLM_API_TIMEOUT = 60
    MAX_RETRIES = 3
    
    # Rate limiting
    MAX_FILES_TO_ANALYZE = 100  # Limit files analyzed to keep costs down
    MAX_FILE_SIZE = 100000  # 100KB
    
    @classmethod
    def validate(cls):
        """Validate necessary configuration"""
        if not cls.GITHUB_TOKEN:
            raise ValueError("GITHUB_TOKEN is required. Please set it in .env file")
        
        if cls.LLM_PROVIDER not in ["claude", "openai"]:
            raise ValueError(f"LLM_PROVIDER must be 'claude' or 'openai', got '{cls.LLM_PROVIDER}'")
        
        if cls.LLM_PROVIDER == "claude" and not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY is required when LLM_PROVIDER is 'claude'")
        
        if cls.LLM_PROVIDER == "openai" and not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required when LLM_PROVIDER is 'openai'")
        
        # Create output directory if it doesn't exist
        os.makedirs(cls.OUTPUT_DIR, exist_ok=True)
