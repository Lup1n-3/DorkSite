import os
import yaml

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
CONFIG_PATH = os.path.join(DATA_DIR, "google_dorker.yaml")

def ensure_data_dirs():
    os.makedirs(DATA_DIR, exist_ok=True)

def load_config():
    ensure_data_dirs()
    if not os.path.isfile(CONFIG_PATH):
        # Crear config básica
        cfg = {
            "Google-API": [],
            "Google-CSE-ID": []
        }
        save_config(cfg)
        return cfg
    with open(CONFIG_PATH, "r") as f:
        try:
            return yaml.safe_load(f) or {"Google-API": [], "Google-CSE-ID": []}
        except Exception:
            return {"Google-API": [], "Google-CSE-ID": []}

def save_config(cfg):
    ensure_data_dirs()
    with open(CONFIG_PATH, "w") as f:
        yaml.safe_dump(cfg, f, default_flow_style=False)
