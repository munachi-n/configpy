import os
import json

class Config:
    def __init__(self, config_dict=None):
        self._config = config_dict or {}
    
    def get(self, key, default=None):
        return self._config.get(key, default)
    
    def set(self, key, value):
        self._config[key] = value
    
    def load_from_env(self):
        for key, value in os.environ.items():
            self.set(key, value)
    
    def load_from_json(self, file_path):
        with open(file_path, 'r') as f:
            self._config = json.load(f)
    
    def to_dict(self):
        return self._config.copy()
    
    def merge(self, other_config):
        self._config.update(other_config.to_dict())

class ConfigLoader:
    @staticmethod
    def load(file_path):
        ext = file_path.split('.')[-1]
        if ext == 'json':
            config = Config()
            config.load_from_json(file_path)
            return config
        elif ext in ('yaml', 'yml'):
            return Config()
        return Config()
