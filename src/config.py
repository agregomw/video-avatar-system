"""
Configuration management for AI Video Avatar Generator
"""
import os
import yaml
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for managing project settings"""
    
    def __init__(self, config_path: str = None):
        self.base_dir = Path(__file__).parent.parent
        self.config_path = config_path or self.base_dir / "config" / "config.yaml"
        self.config = self._load_config()
        
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file"""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                return yaml.safe_load(f)
        return self._default_config()
    
    def _default_config(self) -> Dict[str, Any]:
        """Return default configuration"""
        return {
            'paths': {
                'models': str(self.base_dir / 'models'),
                'data': str(self.base_dir / 'data'),
                'voice_samples': str(self.base_dir / 'data' / 'voice_samples'),
                'face_images': str(self.base_dir / 'data' / 'face_images'),
                'output_videos': str(self.base_dir / 'data' / 'output_videos'),
            },
            'voice': {
                'engine': 'coqui',  # 'coqui' or 'elevenlabs'
                'model': 'tts_models/multilingual/multi-dataset/your_tts',
                'sample_rate': 22050,
                'language': 'en',
            },
            'face': {
                'engine': 'wav2lip',  # 'wav2lip' or 'sadtalker'
                'quality': 'high',
                'fps': 25,
            },
            'video': {
                'resolution': '1920x1080',
                'codec': 'libx264',
                'bitrate': '5000k',
            },
            'api_keys': {
                'elevenlabs': os.getenv('ELEVENLABS_API_KEY'),
                'did': os.getenv('DID_API_KEY'),
            }
        }
    
    def get(self, key: str, default=None):
        """Get configuration value by key (supports nested keys with dot notation)"""
        keys = key.split('.')
        value = self.config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
            else:
                return default
        return value if value is not None else default
    
    def save(self):
        """Save current configuration to YAML file"""
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config_path, 'w') as f:
            yaml.dump(self.config, f, default_flow_style=False)

# Global config instance
config = Config()
