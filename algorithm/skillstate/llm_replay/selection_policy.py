"""Select the first-proposal protocol and publish its solver-facing policy."""
import json
import re

from ..python_replay.bucket_skills import dump
from . import action_rules
from .group_refinement import VERSION as EVENT_VERSION

VERSION = EVENT_VERSION + "_gb_ol_proposal_only_v1"
OPTION_VERSION = EVENT_VERSION + "_pr_mr_proposal_only_v1"
SELECTION_VERSION = EVENT_VERSION + "_gb_mr_ol_proposal_only_v2"
SELECTION_TOOLS = {"GB": "pack", "MR": "enable_device", "OL": "add_section"}
ACTION_VERSION = EVENT_VERSION + "_action_proposal_only_v1"
DEPENDENCY_VERSION = EVENT_VERSION + "_dependency_proposal_only_v2"
STATE_VERSION = EVENT_VERSION + "_state_prediction_proposal_only_v2"
BOOLEAN_VERSION = EVENT_VERSION + "_boolean_free_text_v3"


def publication(family, instance, *, tool=None, skill_schema="", l1_check=None):
    """Default to current actions. Archived switches and field writes keep their original protocol."""
    prefix = instance[:-2]
    if family in (None, "multi_select"):
        if prefix == "PR":
            return OPTION_VERSION, "Applicable Checks"
        if prefix in SELECTION_TOOLS:
            title = {"GB": "Packing Policy", "MR": "Devices That Should Be On", "OL": "Section Policy"}[prefix]
            if prefix == "MR" and tool == "set_device":
                return OPTION_VERSION, title
            if prefix == "OL" and (tool == "write_section" or "section-ids-v2" in skill_schema.split("/")):
                return VERSION, title
            if tool is not None and tool != SELECTION_TOOLS[prefix]:
                raise ValueError(f"{instance}: unexpected selection tool {tool!r}")
            return SELECTION_VERSION, title
    if family == "dependency" and prefix in ("CU", "FP", "R", "W"):
        return DEPENDENCY_VERSION, "Dependency Skill Library"
    if family == "state_prediction" and prefix in ("P", "TK", "Q", "R"):
        return STATE_VERSION, "One-Step State Transitions"
    if family in (None, "boolean") and prefix in ("MX", "OD", "CO", "HT"):
        if l1_check == "predict_cross":
            return BOOLEAN_VERSION, "Boolean Skill"
        return ACTION_VERSION, "L2 Skill Library"
    if family is None and prefix in ("P", "Q"):
        return ACTION_VERSION, "L2 Skill Library"
    raise ValueError("--no-replay supports GB/OL/PR/MR, MX/OD/CO/HT, state_prediction P/TK/Q/R and dependency CU/FP/R/W")


def selection_publication(inputs, instance, section):
    """Resolve the same action edition for planning and the final library manifest."""
    tools = {leaf["event"].get("tool") for parent in section["buckets"] for leaf in parent["event_buckets"]}
    if len(tools) > 1:
        raise ValueError(f"{instance}: mixed selection tools in one library")
    return publication(inputs.family, instance, tool=next(iter(tools), None),
                       skill_schema=getattr(inputs, "skill_schema", ""))


INSTRUCTION = """Infer membership for the supplied option alone across all cases.
Every record in an action bucket contains that action by construction.
Use valid first-use rewards and successful final sets to decide membership.
For a conditional rule, the opposite branch must cover only the remaining
cases. An unconditional "always" branch also matches every conditional case.
Check all buckets for this action, including counterexamples and case
outcomes. Combine cases with the same decision into a short condition using
the original flag names.
Put only Include or Skip on the first line of each effect. Put the option
and observed outcome on the next line."""


CONDITIONS = """Use public task attributes in when, or "always" for a
constant decision. Keep case, profile, record, state and opening identifiers
out of conditions. Cite bucket IDs only in supporting_buckets. Combine identical
conditions and effects into one branch with all supporting buckets."""

REPAIR = """Return only the replacement when fields listed in editable_fields.
Keep the named branch keys. The action, effects, citations and other branches
are fixed. Use each cited bucket's state_counts to look up pre_action_states
and its opening facts. Resolve opening_id by combining shared_opening with
the corresponding entry in openings. Use identical wording for identical
conditions with the same effect. Never invent a distinction to keep branches
separate.
""" + CONDITIONS


_EXAMPLE = re.compile(
    r"\b(?:(?:GB|MR|OL)\d{2}(?:-\d+)?|(?:R|S|O|E)\d+|profile[ _-]\d+|step/\d+|"
    r"(?:task|profile|case|sample|training|record|bucket|state|opening|instance|trajectory|work[ _-]?order)"
    r"[ _-]?(?:ids?|number|index)|source[./]case)\b|"
    r"\b(?:case|profile|sample|trajectory|record|bucket|state|opening|work[ _-]?order)"
    r"\s*(?:[=!<>]|\b(?:in|matches|prefix|suffix)\b|#?\d+)", re.I)


def condition_check(records, evidence):
    """Keep local evidence keys out of a policy while allowing catalog IDs and public fact names."""
    identifiers = set(evidence.get("openings", ())) | set(evidence.get("pre_action_states", ()))
    identifiers.update(evidence.get("concrete_events", ()))
    identifiers.update(row["case"] for row in evidence.get("case_outcomes", ()))
    for row in records:
        identifiers.update((row["record_id"], row["bucket_id"], row["source"]["case"]))
    literals = "|".join(re.escape(s) for s in sorted(identifiers, key=len, reverse=True) if len(s) > 1)
    local = re.compile(r"(?<!\w)(?:" + literals + r")(?!\w)", re.I) if literals else None

    def check(condition):
        hit = _EXAMPLE.search(condition) or (local and local.search(condition))
        if hit:
            raise action_rules.ExampleIdentifier(hit.group())

    return check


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
    if isinstance(policy, str):
        tmp.write_bytes(text.encode("utf-8"))
    else:
        tmp.write_text(text, encoding="utf-8")
    tmp.replace(target)
    return dict(round=0, policy=policy)
