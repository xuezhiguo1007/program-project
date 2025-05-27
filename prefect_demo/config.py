"""
Configuration module for Prefect distributed task scheduling demo.
"""

import os
import json
from pathlib import Path
from typing import Dict, Any, Optional


def get_config_path() -> Path:
    """
    Get the path to the configuration file.
    
    Returns:
        Path to configuration file
    """
    # Check for config path in environment variable
    env_config_path = os.environ.get("PREFECT_DEMO_CONFIG")
    if env_config_path:
        return Path(env_config_path)
    
    # Default to config.json in the user's home directory
    return Path.home() / ".prefect_demo_config.json"


def get_config(config_path: Optional[Path] = None) -> Dict[str, Any]:
    """
    Get the configuration.
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        Configuration dictionary
    """
    if config_path is None:
        config_path = get_config_path()
    
    # Default configuration
    default_config = {
        "prefect_api_url": os.environ.get("PREFECT_API_URL", "http://127.0.0.1:4200/api"),
        "worker_pool": "default-pool",
        "work_queue": "default",
        "max_concurrent_tasks": 10,
        "log_level": "INFO",
    }
    
    # If config file exists, load it
    if config_path.exists():
        try:
            with open(config_path, "r") as f:
                user_config = json.load(f)
                default_config.update(user_config)
        except Exception as e:
            print(f"Error loading config from {config_path}: {e}")
    
    return default_config


def save_config(config: Dict[str, Any], config_path: Optional[Path] = None) -> None:
    """
    Save the configuration.
    
    Args:
        config: Configuration dictionary
        config_path: Path to configuration file
    """
    if config_path is None:
        config_path = get_config_path()
    
    # Create parent directories if they don't exist
    config_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Write the configuration
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)
