import json
from pathlib import Path
from typing import Dict, Any


class ConfigManager:
    def __init__(self, config_file: str = "config.json"):
        self.config_file = Path(config_file)
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except Exception:
                pass
        
        return self._get_default_config()

    def _get_default_config(self) -> Dict[str, Any]:
        return {
            "output_directory": str(Path.home() / "Documents" / "PiperTTS_Output"),
            "default_voice": "en_US-lessac-medium",
            "default_speed": 1.0,
            "sample_rate": 22050,
            "chunk_size": 1000,
            "quality": "medium",
            "pause_duration_ms": 200,
            "thread_count": 4
        }

    def save_config(self) -> bool:
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            return True
        except Exception as e:
            print(f"Failed to save config: {e}")
            return False

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self.config[key] = value

    def update(self, updates: Dict[str, Any]) -> None:
        self.config.update(updates)
