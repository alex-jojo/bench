"""Prepare inputs to merge twenty frozen trajectory skills."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

import hashlib
from pathlib import Path
from offline_skill_pyramid.mail import CONFIG as MAIL_CONFIG
from .__main__ import load_config
from .adapters import create_adapter
from .public_rules import skill_rules

MEDIA = (Path(__file__).resolve().parents[2] / "storage").resolve()

PYRAMID = MEDIA / "skill_pyramid"

ENGLISH_SEEDS = PYRAMID / "english_seeds_v1"

PROMPT = Path(__file__).with_name("qwen_merge20_prompt.txt")


def digest(body):
    return hashlib.sha256(body).hexdigest()


def merge_input(prepared, hashes, group, system):
    env, instance = group["environment"], group["instance"]
    key = f"{env}/{instance}"
    if group["key"] != key or group["group_path"] != f"groups/{key}" or group["skill_count"] != 20:
        raise ValueError(f"Invalid frozen source group: {key}")
    skill_text_dir = group.get("skill_text_dir", "originals")
    if skill_text_dir not in {"originals", "english"} or (skill_text_dir == "english" and env != "mail_mixed"):
        raise ValueError(f"Invalid frozen skill directory for {key}")
    originals = prepared / group["group_path"] / skill_text_dir
    prefix = "R" if env in {"pr01_suite", "workflow_dependency"} else "H"
    names = [f"{prefix}{n:02}.md" for n in range(1, 21)]
    if sorted(path.name for path in originals.glob("*.md")) != names:
        raise ValueError(f"Expected exactly twenty original skills: {key}")

    parts, sources = [], []
    for name in names:
        path = originals / name
        body = path.read_bytes()
        sha = digest(body)
        relative = path.relative_to(prepared).as_posix()
        if sha != hashes.get(relative) or not body.strip():
            raise ValueError(f"Frozen skill is empty or differs from its receipt: {path}")
        parts.append((path.stem, body.decode("utf-8")))
        sources.append({"id": path.stem, "path": str(path), "sha256": sha})
    # Retrieval uses only the verified source paths and never sends this message.
    if not system:
        return merge_messages(key, parts, system, public_context=""), sources
    from . import bool_protocol
    if env == "order_checkout":
        from .family_inputs import FamilyInputs
        return bool_protocol.merge_messages(FamilyInputs("boolean", instance).merge_context(), parts), sources
    adapter = evaluation_adapter(group)
    if env == "mail_mixed" and adapter.bool_protocol:
        return bool_protocol.merge_messages(skill_rules(adapter, instance), parts), sources
    return merge_messages(key, parts, system, public_context=skill_rules(adapter, instance),
                          public_first=env == "puzzle"), sources


def merge_messages(key, parts, system, *, public_context, public_first=False):
    if public_first:
        system = public_context + "\n\n" + system.strip()
    elif public_context:
        system = (system.rstrip() + "\n\n### Public task rules\n\n" + public_context
                  + "\n\nThese rules describe the task the skill will guide. Return one Markdown skill.")
    sections = [f"## Source {ident}\n\n{text}" for ident, text in parts]
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": f"Instance: {key}\n\n" + "\n\n".join(sections)},
    ]


def evaluation_adapter(group):
    env, instance = group["environment"], group["instance"]
    if env == "mail_mixed":
        config = load_config(MAIL_CONFIG)
        return create_adapter(env, config["data"], config.get("prompt_dir"))
    if env == "pr01_suite":
        if group["version"] != "approved_AF_10success_10failure_short_ids_20261109":
            raise ValueError("PR seeds must match the A鈥揊 native-ID twelve-instance suite")
        config = load_config(Path(__file__).with_name("configs") / "pr01_af_twelve.example.json")
        adapter = create_adapter(env, config["data"], config.get("prompt_dir"))
        if instance not in adapter.instances():
            raise ValueError(f"PR seed instance is absent from the current suite: {instance}")
        return adapter
    if env == "puzzle":
        config = load_config(Path(__file__).with_name("configs") / "puzzle.json")
        return create_adapter(env, config["data"], config.get("prompt_dir"))
    if env == "workflow_dependency":
        from workflow_dependency_env.adapter import SuiteAdapter

        return SuiteAdapter(MEDIA / "workshop/suites/w01_suite12_four_gpu6_20261109_v1/data")
    raise ValueError(f"Unsupported merge environment: {env}")
