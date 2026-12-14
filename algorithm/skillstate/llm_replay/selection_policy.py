"""Publish compact multi-select decisions or the original v8 action text."""
import json

from ..python_replay.bucket_skills import dump
from ..transition_evidence import GUIDES
from .group_refinement import VERSION as EVENT_VERSION

VERSION = EVENT_VERSION + "_gb_ol_proposal_only_v1"
OPTION_VERSION = EVENT_VERSION + "_pr_mr_proposal_only_v1"
ACTION_VERSION = EVENT_VERSION + "_action_proposal_only_v1"
DEPENDENCY_VERSION = EVENT_VERSION + "_dependency_proposal_only_v2"
STATE_VERSION = EVENT_VERSION + "_state_prediction_proposal_only_v1"


def publication(family, instance):
    prefix = instance[:-2]
    if family in (None, "multi_select") and prefix in ("GB", "OL"):
        return VERSION, "Packing Policy" if prefix == "GB" else "Section Policy"
    if family in (None, "multi_select") and prefix in ("PR", "MR"):
        return OPTION_VERSION, ("Applicable Checks" if prefix == "PR" else "Devices That Should Be On")
    if family == "dependency" and prefix in ("CU", "FP", "R", "W"):
        return DEPENDENCY_VERSION, "Dependency Skill Library"
    if family == "state_prediction" and prefix in GUIDES:
        return STATE_VERSION, "One-Step State Transitions"
    if ((family in (None, "boolean") and prefix in ("MX", "OD")) or
            (family is None and prefix in ("P", "Q"))):
        return ACTION_VERSION, "L2 Skill Library"
    raise ValueError("--no-replay supports GB/OL/PR/MR, MX/OD, state_prediction P/TK/Q/R and dependency CU/FP/R/W")


INSTRUCTION = """L1 skills are hypotheses. They may conflict with each other or with the
recorded facts. Examine all (pre-action state, event, effect) triples across
this action's buckets, including counterexamples. Use the recorded evidence
and case outcomes to resolve conflicts yourself before writing the rule.
Prefer the recorded facts when an L1 claim disagrees with them. Combine cases
with the same decision into a short condition using the original flag names.
Put only Include or Skip on the first line of each effect. Put the option
and observed outcome on the next line. Keep any remaining ambiguity in
unresolved."""


def action_label(event):
    args = event["arguments"]
    if event["tool"] in ("inspect", "enable_device", "set_device"):
        key = "check_id" if event["tool"] == "inspect" else "device"
        return args[key], f"**{args[key]}**"
    if event["tool"] == "pack":
        return args["item"], f"**{args['item']}**"
    if event["tool"] == "add_section":
        return args["section"], f"**{args['section']}**"
    if event["tool"] != "write_section":
        raise ValueError("Unsupported multi-select action")
    # Distinguish literal writes from reference bindings, even for the same section.
    copies, bindings = [], []
    for key, value in args.get("fields", {}).items():
        if isinstance(value, dict) and set(value) == {"reference"}:
            if value["reference"] == key:
                copies.append(key)
            else:
                bindings.append(f"{key} from reference.{value['reference']}")
        else:
            bindings.append(f"{key} = {json.dumps(value, ensure_ascii=False)}")
    if copies:
        bindings.insert(0, "copy " + ", ".join(copies) + " from reference")
    extra = " (" + ", ".join(bindings) + ")" if bindings else ""
    return args["section"], f"**{args['section']}**{extra}"


def render(policy):
    """Show every decision in order. Preserve nonstandard wording and unresolved cases."""
    rule, = policy["rules"]
    option, label = action_label(rule["event"])
    pieces = []
    for branch in rule["branches"]:
        when = branch["when"].strip().rstrip(".")
        effect = branch["effect"].strip()
        first = effect.splitlines()[0].strip().rstrip(".")
        decision, _, rest = first.partition(" ")
        if decision in ("Include", "Skip") and rest in ("", option, repr(option), json.dumps(option)):
            if rule["event"]["tool"] in ("enable_device", "set_device"):
                target = "ON" if decision == "Include" else "OFF"
                text = f"Always {target}" if when.lower() == "always" else f"{target} if {when}"
            elif when.lower() == "always":
                text = f"Always {decision.lower()}"
            else:
                text = f"{decision} if {when}"
        else:
            verbatim = " ".join(effect.splitlines())
            text = verbatim if when.lower() == "always" else f"When {when}, {verbatim}"
        pieces.append(text if text.endswith((".", "!", "?")) else text + ".")
    pieces.extend("Unresolved — " + note for note in policy["unresolved"])
    return f"- {label} — " + (" ".join(pieces) or "No rule supplied.") + "\n"


def publish(folder, policy, records, text):
    dump(folder / "selection.json", dict(selected_round=0, replay=False, records=len(records)))
    target = folder / "SKILL.md"
    tmp = target.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(target)
    return dict(round=0, policy=policy)
