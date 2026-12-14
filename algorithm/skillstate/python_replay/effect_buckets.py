"""Group projected JSONL triples by instance, observed effect, then exact event."""
import argparse
import hashlib
import json
from pathlib import Path

from .dependency_evidence import with_opening_inventory
from .legacy_effects import observed_effect as legacy_effect
from .public_steps import initial_outputs
from .state_diff import evidence_effect
from .task_effects import DEPENDENCY_PROFILE, PUBLIC_SCHEMAS, SEMANTIC_SCHEMA, bucket_signature


COMPLETION_TOOLS = {"GB": "seal", "PR": "submit_report", "MR": "ready", "OL": "submit"}
DEPENDENCY_PROTOCOL = {
    "CU": {"inspect", "submit_installation"},
    "FP": {"inspect", "publish"},
    "R": {"inspect", "aggregate", "publish"},
    "W": {"inspect"},
}
OUTCOME_INSTRUCTION = (
    "case_outcomes are later public observations from the named training cases. Use them to "
    "check which choices were required, including choices never tried in that case. A failed "
    "episode alone does not identify the wrong choice. A rejected call or a missing final grade "
    "does not establish success. Do not use later facts as pre-action "
    "conditions, assign terminal credit to individual actions, or write rules for submission."
)


def outcome_instruction(examples):
    if examples and examples[0].get("kind") == "protocol_receipt":
        return ("case_outcomes are public protocol receipts for the named training work orders. "
                "Use the observed inventory, completed operations and acceptance results as evidence for "
                "the target action. A later receipt is not a pre-action fact. A failed order alone does "
                "not identify a missing prerequisite. For a workshop product submission, infer any "
                "hidden acceptance requirements. The work order already specifies local handoffs.")
    return OUTCOME_INSTRUCTION


def completion_tool(family, instance):
    # Legacy effect exports have no family metadata. These four instance prefixes
    # are unique to the interactive multi-select suites.
    return COMPLETION_TOOLS.get(instance.split("/")[-1][:-2]) if family in (None, "multi_select") else None


def evidence_channel(row, family, instance):
    closing = completion_tool(family, instance)
    if closing and row["event"].get("tool") == closing:
        return "completion_steps"
    if family == "dependency":
        prefix = instance.split("/")[-1][:-2]
        name = row["event"].get("name")
        if name in DEPENDENCY_PROTOCOL.get(prefix, ()):
            return "protocol_steps"
        if prefix == "W" and name == "finish_work_order":
            order = row["condition"].get("opening", {}).get("initial", row["condition"])
            if str(order.get("required_output", "")).startswith("output:"):
                return "protocol_steps"
    return None


def protocol_receipt(row):
    condition = row["condition"]
    order = condition.get("opening", {}).get("initial", condition)
    receipt = {k: row[k] for k in ("case", "action_id", "event", "after_state", "observations", "outcome") if k in row}
    receipt.update(kind="protocol_receipt", before_state=condition.get("state", {}),
                   work_order={k: order[k] for k in ("required_output", "target") if k in order})
    feedback = row.get("feedback", {})
    receipt["feedback"] = {k: v for k, v in feedback.items() if not k.startswith("terminal.")}
    for key, value in feedback.items():
        if key.startswith("terminal."):
            receipt["feedback"][key] = ({k: value[k] for k in ("task_success", "correct_submission", "reason") if k in value}
                                         if isinstance(value, dict) else value)
    if "opening" not in condition:
        receipt["before_state"] = condition
        terminal = row.get("terminal_result") or {}
        if row["event"].get("name") in {"publish", "submit_installation", "finish_work_order"}:
            receipt["feedback"].update({k: terminal[k] for k in ("task_success", "correct_submission")
                                        if isinstance(terminal.get(k), bool)})
    return receipt


def case_outcomes(section):
    """Keep later evidence outside the action conditions and replay population."""
    result = [protocol_receipt(row) for row in section.get("protocol_steps", [])]
    for row in section.get("completion_steps", []):
        example = {k: row[k] for k in ("case", "action_id", "event", "after_state", "observations", "feedback", "outcome")
                   if k in row}
        if "opening" in row["condition"]:
            example["opening"] = row["condition"]["opening"]
            example["before_completion"] = row["condition"].get("state", {})
        else:
            example["condition"] = row["condition"]
            terminal = row.get("terminal_result") or {}
            if isinstance(terminal.get("task_success"), bool):
                example["task_success"] = terminal["task_success"]
        result.append(example)
    def chronological(row):
        step = row["action_id"].removeprefix("step/")
        return (row["case"], int(step) if step.isdigit() else float("inf"), row["action_id"])
    return sorted(result, key=chronological)


def json_key(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def observed_effect(row, *, legacy=False):
    if row.get("schema") == "public_action_v3":
        return evidence_effect(row)
    return legacy_effect(row, legacy=legacy)


def with_inspection_evidence(rows):
    """Recover prior public citation bindings when regrouping older action exports."""
    receipts, reports = {}, []
    for row in rows:
        if row.get("family") == "multi_select" and row["instance"].startswith("PR") and row.get("schema") == "public_action_v3":
            tool = row["event"].get("tool")
            episode = row["instance"], row["case"]
            if tool == "inspect":
                obs = row["observations"]
                if "observation.evidence_id" in obs and "observation.check_id" in obs:
                    step = int(row["action_id"].removeprefix("step/"))
                    refs = row["refs"]["outcome"]
                    binding = {k: refs["observations/observation." + k] for k in ("check_id", "evidence_id")}
                    receipts.setdefault(episode, []).append((step, obs["observation.evidence_id"],
                                                             obs["observation.check_id"], binding))
            elif tool == "submit_report" and "inspection_evidence" not in row["condition"]:
                reports.append((episode, row))
                continue
        yield row
    for episode, row in reports:
        step = int(row["action_id"].removeprefix("step/"))
        prior = [item for item in sorted(receipts.get(episode, []), key=lambda r: r[0]) if item[0] < step]
        if prior:
            condition = {**row["condition"], "inspection_evidence": {r[1]: r[2] for r in prior}}
            refs = row["refs"]
            before = {**refs["before"], "inspection_evidence": {r[1]: r[3] for r in prior}}
            row = {**row, "condition": condition, "refs": {**refs, "before": before}}
        yield row


def group(rows):
    groups = {}
    evidence = {}
    seen = set()
    version = None
    families = {}
    scopes = {}
    for row in with_inspection_evidence(rows):
        current = SEMANTIC_SCHEMA if row.get("schema") == "public_action_v3" else "effect_event_v2"
        if version and current != version:
            raise ValueError("Mixed projection schemas")
        version = current
        family = row.get("family")
        iid = row["instance"]
        scopes.setdefault(iid, set()).add(family)
        key = family, iid, row["case"], row["action_id"]
        if key in seen:
            raise ValueError(f"Duplicate step: {key}")
        seen.add(key)
        effects = groups.setdefault((family, iid), {})
        channel = evidence_channel(row, family, iid)
        if channel:
            evidence.setdefault((family, iid), {}).setdefault(channel, []).append(row)
            continue
        if family == "dependency" and current == SEMANTIC_SCHEMA:
            row = with_opening_inventory(row)
        event, effect = bucket_signature(row) if current == SEMANTIC_SCHEMA else (row["event"], observed_effect(row))
        events = effects.setdefault(json_key(effect), {})
        events.setdefault(json_key(event), []).append(row)
    instances = {}
    for (family, iid), effects in groups.items():
        instance = iid if len(scopes[iid]) == 1 else f"{family}/{iid}"
        families[instance] = family
        buckets = []
        for effect_key, events in sorted(effects.items()):
            leaves = [{"event": json.loads(event_key), "count": len(members), "members": members}
                      for event_key, members in sorted(events.items())]
            buckets.append({"effect": json.loads(effect_key), "event_buckets": leaves,
                            "count": sum(leaf["count"] for leaf in leaves)})
        instances[instance] = {"buckets": buckets, **evidence.get((family, iid), {})}
    result = {"schema": version or "effect_event_v2", "instances": instances}
    if version in PUBLIC_SCHEMAS:
        result["families"] = families
        if "dependency" in families.values():
            result["dependency_profile"] = DEPENDENCY_PROFILE
    return result


def separate_protocol_steps(section, family, instance):
    """Read pre-split public bucket files without changing their schema or source rows."""
    if not completion_tool(family, instance) and family != "dependency":
        return section
    moved = {}
    buckets = []
    for parent in section["buckets"]:
        leaves = []
        for leaf in parent["event_buckets"]:
            retained = []
            for row in leaf["members"]:
                channel = evidence_channel(row, family, instance)
                if channel:
                    moved.setdefault(channel, []).append(row)
                else:
                    retained.append(row)
            if len(retained) == len(leaf["members"]):
                leaves.append(leaf)
            elif retained:
                leaves.append({**leaf, "members": retained, "count": len(retained)})
        if leaves:
            buckets.append({**parent, "event_buckets": leaves, "count": sum(leaf["count"] for leaf in leaves)})
    if not moved:
        return section
    return {**section, "buckets": buckets, **{k: [*section.get(k, []), *v] for k, v in moved.items()}}


def action_section(data, instance):
    section = data["instances"][instance]
    if data.get("schema") in PUBLIC_SCHEMAS | {"effect_event_v1", "effect_event_v2"}:
        return separate_protocol_steps(section, data.get("families", {}).get(instance), instance)
    return section


def for_family(data, family):
    """Select unambiguous instance-local keys for training in one benchmark family."""
    if data.get("schema") not in PUBLIC_SCHEMAS:
        if family == "dependency" and data.get("schema") in {"effect_event_v1", "effect_event_v2"}:
            return {**data, "families": dict.fromkeys(data["instances"], family)}
        return data
    keys = [k for k, v in data["families"].items() if v == family]
    return {**data, "instances": {k.split("/")[-1]: data["instances"][k] for k in keys},
            "families": {k.split("/")[-1]: family for k in keys}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("triples", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = args.triples.read_bytes()
    result = group(json.loads(line) for line in data.splitlines() if line.strip())
    result["source_sha256"] = hashlib.sha256(data).hexdigest()
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
