import json
import os
from typing import Dict, Any
from dotenv import load_dotenv

class ConfigLoader:
    """Load configuration from JSON file and environment variables"""
    
    def __init__(self, config_path: str = "config/config.json"):
        load_dotenv()
        self.config_path = config_path
        self.config = self._load_config()
        self.api_keys = self._load_api_keys()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from JSON file"""
        try:
            with open(self.config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Configuration file not found at {self.config_path}")
        except json.JSONDecodeError:
            raise ValueError(f"Invalid JSON in configuration file {self.config_path}")
    
    def _load_api_keys(self) -> Dict[str, str]:
        """Load API keys from environment variables"""
        required_keys = ['GROQ_API_KEY', 'HUBSPOT_API_KEY', 'SENDGRID_API_KEY']
        api_keys = {}
        
        for key in required_keys:
            value = os.getenv(key)
            if not value:
                raise ValueError(f"Missing required environment variable: {key}")
            api_keys[key] = value
        
        return api_keys
    
    def get_config(self, key: str) -> Any:
        """Get configuration value by key"""
        return self.config.get(key)
    
    def get_api_key(self, service: str) -> str:
        """Get API key for specific service"""
        key_map = {
            'groq': 'GROQ_API_KEY',
            'hubspot': 'HUBSPOT_API_KEY',
            'sendgrid': 'SENDGRID_API_KEY'
        }
        return self.api_keys.get(key_map.get(service, ''), '')