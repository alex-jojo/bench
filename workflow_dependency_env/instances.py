"""Load the private fixed mechanisms; no datasets, model or server access."""
from pathlib import Path
import json

from .core import NODES

CONFIGS = Path(__file__).resolve().parent / "configs"
INSTANCE_IDS = tuple(f"W{i:02d}" for i in range(1, 13))


def instances():
    return list(INSTANCE_IDS)


def load_mechanism(instance):
    if instance not in INSTANCE_IDS:
        raise ValueError("Unknown flow-dependency instance")
    config = json.loads((CONFIGS / (instance + ".json")).read_text(encoding="utf-8"))
    if config["instance"] != instance or set(config["rule"]) != set(NODES):
        raise ValueError("Invalid mechanism identity or stations")
    for node, parents in config["rule"].items():
        if not isinstance(parents, list) or len(parents) != len(set(parents)) or not set(parents) <= set(NODES):
            raise ValueError("Invalid AND prerequisites")
        seen = set(parents)
        while True:
            expanded = seen | {p for current in seen for p in config["rule"][current]}
            if expanded == seen:
                break
            seen = expanded
        if node in seen:
            raise ValueError("Cyclic processing prerequisites")
    for required in config["goals"].values():
        if not isinstance(required, list) or not set(required) <= set(NODES):
            raise ValueError("Invalid product acceptance")
    return config
