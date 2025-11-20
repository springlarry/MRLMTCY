
import json
import os

# Default fallbacks in case config is missing
DEFAULT_ENV_FACTORS = {
    "GB": 1.0, "GF": 2.0, "GM": 4.0, "NS": 4.0, "NU": 10.0,
    "AIC": 4.0, "AIF": 5.0, "AUC": 5.0, "AUF": 8.0,
    "SF": 0.5, "MF": 10.0, "ML": 30.0
}

DEFAULT_QUALITY_FACTORS = {
    "JANTXV": 0.1, "JANTX": 0.5, "JAN": 1.0,
    "LOWER": 3.0, "COMMERCIAL": 10.0
}

def load_config():
    # Try to locate config/gjb299_tables.json relative to project root
    # Current file is src/models/constants.py -> root is ../../
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    config_path = os.path.join(base_dir, 'config', 'gjb299_tables.json')

    data = {}
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                data = json.load(f)
        except Exception as e:
            print(f"Warning: Failed to load config file: {e}. Using defaults.")
    else:
        print(f"Warning: Config file not found at {config_path}. Using defaults.")

    return data

_config_data = load_config()

ENV_FACTORS = _config_data.get("ENV_FACTORS", DEFAULT_ENV_FACTORS)
QUALITY_FACTORS = _config_data.get("QUALITY_FACTORS", DEFAULT_QUALITY_FACTORS)

# Helper to access other configurable parameters
def get_config_param(section, key, default=None):
    return _config_data.get(section, {}).get(key, default)
