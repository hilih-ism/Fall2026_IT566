import yaml


def load_config(filepath):
    with open(filepath, "r", encoding="utf-8") as config_file:
        return yaml.safe_load(config_file)