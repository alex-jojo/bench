"""Compatibility imports for callers of the original benchmark build helper."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from offline_skill_pyramid import UPSTREAM_COMMIT as REVISION
from offline_skill_pyramid.bridge import build as build_offline
from offline_skill_pyramid.core import tree as tree_hashes


def build(iid, seed_collection, group_dir, model, upstream):
    return build_offline(iid, seed_collection, group_dir, model, upstream)
