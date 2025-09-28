import json

def load_config(path="input.json"):
    """Charge la configuration depuis input.json"""
    try:
        with open(path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
