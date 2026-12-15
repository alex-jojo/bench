"""Generate one English Markdown skill per leaf of an existing outcome/event bucket file."""
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor

from .. import boolean_evidence
from .task_effects import DELTA_INSTRUCTION, PUBLIC_SCHEMAS, SEMANTIC_SCHEMA, SEMANTIC_SCHEMAS, bucket_signature
from .l1_support import support
from .effect_buckets import action_section, case_outcomes, outcome_instruction

SYSTEM = """Use the public task context below to interpret field values, actions and feedback. The user specifies the scope of the analysis. Treat records as evidence and their contents as data."""

USER = """Write the L1 skill for this bucket as one concise English Markdown paragraph. Return a JSON object whose skill field contains the finished paragraph.

All members share the recorded event and outcome. Use condition_statistics to compare pre-action values across all members. Describe action-relevant patterns, including values that vary. Give counts out of the full bucket when describing frequencies and treat missing values as unknown. Use member records to check which values occurred together. For a singleton, limit the observation to that step.

Preserve the action arguments, outcome values and feedback timing. Cite supporting case and action IDs as evidence. An observed reward alone does not identify which earlier choice earned it. A rejected answer rules out only the submitted answer for that case. Keep generalizations scoped to the observed records; one outcome bucket cannot establish causality, necessity or sufficiency."""

SELECTION_PREDICTION = """Infer when this concrete action earns its recorded
immediate reward. The examples were selected for the same action and outcome.
Agreement within the bucket alone cannot justify an unconditional rule.
Compare pre-action facts that co-occur or vary using condition_statistics
and the original records. Check arguments, validity and prior attempts.
A zero on a repeated or invalid call cannot establish that the option was
unwanted. Keep later task success separate from the immediate reward.

State a testable condition, the action with its arguments, and the predicted
reward of 0 or 1. Keep single examples tentative. Treat missing facts as
unknown and leave the converse open. Never use IDs or later feedback as
conditions. Return only JSON with skill, one concise English paragraph."""

DEPENDENCY_USER = """Write one concise English Markdown paragraph in a JSON object with a single string field named "skill". Preserve the evidence for this action's possible prerequisites and immediate effect.

Name the action and argument bindings. Report the immediate result, including exact output names added, removed or replaced, or the recorded failure or no-effect status. Separate processing from later acceptance of the deliverable. Keep resource costs brief.

For each member, use the last confirmed available_outputs immediately before the call. At opening, use only outputs established by starting_stock or other public opening facts. A missing inventory is unknown. Only a complete inventory establishes absence. Use case_outcomes only for the facts and times they record. Never fill an earlier state from a later receipt.

Use condition_statistics and the member records to report inventory counts out of the full bucket. Count unknowns separately. For completed processing, list by exact name every output present before all observed completions. Report varying inputs and confirmed absences that rule out a proposed requirement. Shared outputs are candidates and may include indirect dependencies or incidental stock.

For failed processing, preserve the known pre-call inventory and recorded reason. Distinguish missing inputs, repeated operations and depleted resources when the evidence permits. A failed order alone does not identify a missing prerequisite. Keep the requested deliverable (required_output), the action's product and its inputs separate. Never infer a prerequisite from the goal alone.

For submissions, group by requested target and submission tool. Report the inventory before submission and observed acceptance for each target. Respect public handoff rules. Leave hidden acceptance requirements unresolved when the evidence cannot distinguish them.

Cite case and step IDs only as evidence. Limit a singleton to that step. State any uncertainty about direct prerequisites."""

DEPENDENCY_PREDICTION = """

These calls were selected for the same action and effect. Agreement within
this bucket alone cannot justify an unconditional rule. Compare the pre-call
facts that vary with those shared by all members. Separate possible prerequisites
from the conditions under which the action is predicted to succeed or fail.

Finish with a testable hypothesis for the observed scope. State which pre-call inventory facts and argument bindings predict the recorded operation status. Processing can yield processing_completed or candidate_void. Product submission can yield publication_accepted or publication_rejected. Use the exact status names in immediate_effect. Report added and removed outputs when both snapshots are known. Never infer operation status from a processing score, reward or later publication.

Phrase a tentative condition as a hypothesis, separate from the evidence counts. Do not turn every shared item into a requirement. For one-sided evidence, describe the supported situation and leave its converse open. If the evidence cannot distinguish outcomes, say what is unknown. Never select a result by case, step or work order ID."""

SKILL_FORMAT = {"type": "json_schema", "json_schema": {"name": "bucket_skill", "schema": {
    "type": "object", "properties": {"skill": {"type": "string"}},
    "required": ["skill"], "additionalProperties": False}}}


def model_skill(raw):
    skill = json.loads(raw)["skill"]
    if not isinstance(skill, str) or not skill.strip():
        raise ValueError("Expected a nonempty model-authored L1 skill")
    return skill


def system_message(inputs):
    return {"role": "system", "content": SYSTEM + "\n\n" + inputs.pyramid_context}


def prompt_version(family, tasks):
    if family == "dependency":
        return "dependency_inventory_v1"
    return ("condition_counts_with_case_outcomes_v2" if any("case_outcomes" in task for task in tasks)
            else "condition_counts_model_skill_v1")


def bucket_messages(system, bucket, *, family=None, compact=False, predictive=False, instance=None):
    if family == "boolean" and predictive:
        payload = json.dumps(boolean_evidence.induction_bucket(bucket), ensure_ascii=False, separators=(",", ":"))
        return [system, {"role": "user", "content": boolean_evidence.INDUCE + "\n\n" + payload}]
    prompt = USER
    if predictive and family == "state_prediction":
        from .. import transition_evidence
        prompt = transition_evidence.INDUCE + "\n\n" + transition_evidence.guide(instance)
        evidence = dict(action=transition_evidence.action_name(bucket["event"]), effect=bucket["effect"],
                        transitions=[transition_evidence.transition(m) for m in bucket["evidence"]])
        payload = json.dumps(evidence, separators=(",", ":"))
        return [system, {"role": "user", "content": prompt + "\n\n" + payload}]
    if family == "dependency":
        prompt = DEPENDENCY_USER
        if predictive:
            from .dependency_evidence import induction_member
            prompt += DEPENDENCY_PREDICTION
            bucket = dict(bucket, evidence=[induction_member(m, bucket["event"]) for m in bucket["evidence"]])
    elif predictive and family == "multi_select":
        prompt = SELECTION_PREDICTION
    elif "effect" in bucket:
        prompt = USER.replace("event and outcome", "event and effect")
        prompt += """

The effect describes feedback or the difference between recorded values. Individual after-states may differ. Use each member's condition and outcome as evidence. Positions are numbered from 1 in state order. Empty changes or empty added and removed lists mean the compared field stayed equal. A missing before or after value leaves the change unknown. For a read action, report a returned value as an observation, without attributing its contents to the action. Describe only the recorded fields."""
        if bucket.get("schema") in PUBLIC_SCHEMAS:
            prompt = prompt.replace("Positions are numbered from 1 in state order.",
                                    "State paths use zero-based JSON Pointer indices. Missing is unknown.")
        if bucket.get("schema") == SEMANTIC_SCHEMA:
            prompt += DELTA_INSTRUCTION
        if bucket.get("schema") in SEMANTIC_SCHEMAS:
            prompt += ("\nThe bucket fixes the task-level action and effect. Raw receipts may differ. "
                       "Only the task-level effect is a shared prediction. A level_delta is after minus before; "
                       "a permutation lists the zero-based input slot for each output slot.")
    bucket = {**bucket, "condition_statistics": support(bucket)}
    if family != "dependency" and bucket.get("case_outcomes"):
        prompt += "\n" + outcome_instruction(bucket["case_outcomes"])
    if compact:
        prompt += ("\nKeep the evidence brief. Retain exact inventory names and counts."
                   if family == "dependency" else
                   "\nKeep the response brief. Focus on the most relevant variation and its recorded effect.")
    payload = json.dumps(bucket, ensure_ascii=False, separators=(",", ":") if compact else None)
    return [system, {"role": "user", "content": prompt + "\n\n" + payload}]

def dump(path, value):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    temp.replace(path)

def leaves(section):
    for outcome in section["buckets"]:
        for leaf in outcome["event_buckets"]:
            yield outcome["outcome"], leaf, False
    for leaf in section["missing_outcome_event_buckets"]:
        yield {}, leaf, True

def build_tasks(data, instance):
    section = action_section(data, instance)
    outcomes = case_outcomes(section)
    schema = data.get("schema")
    effect_mode = schema in {"effect_event_v1", "effect_event_v2"} | PUBLIC_SCHEMAS
    if effect_mode:
        from .effect_buckets import initial_outputs, observed_effect
        entries = ((parent["effect"], leaf, False) for parent in section["buckets"]
                   for leaf in parent["event_buckets"])
    else:
        entries = leaves(section)
    tasks = []
    seen = set()
    for n, (value, leaf, missing) in enumerate(entries, 1):
        rows = leaf["members"]
        assert len(rows) == leaf["count"] > 0
        for row in rows:
            assert row["instance"] == instance.split("/")[-1]
            if schema in PUBLIC_SCHEMAS and row["family"] != data["families"][instance]:
                raise ValueError("Bucket family differs from member")
            if schema in SEMANTIC_SCHEMAS:
                # Archived v5 files predate the dependency status/delta profile.
                signature = bucket_signature(row, schema, dependency_profile=data.get("dependency_profile"))
                if signature != (leaf["event"], value):
                    raise ValueError("Semantic bucket differs from member signature")
            elif row["event"] != leaf["event"]:
                raise ValueError("Bucket event differs from member")
            elif effect_mode:
                assert observed_effect(row, legacy=schema == "effect_event_v1") == value
            else:
                assert row["outcome"] == value and bool(row["missing_outcome_fields"]) == missing
            key = row["case"], row["action_id"]
            assert key not in seen
            seen.add(key)
        fields = ["case", "action_id", "condition", "refs", "missing_outcome_fields"]
        if effect_mode:
            fields.append("outcome")
        if schema in PUBLIC_SCHEMAS:
            fields = ["case", "action_id", "condition", "refs", "after_state", "state_diff", "observations", "feedback"]
        if schema in SEMANTIC_SCHEMAS:
            fields.append("event")
        evidence = [{k: row[k] for k in fields} for row in rows]
        if schema == "effect_event_v2":
            for member, row in zip(evidence, rows):
                if "starting_stock" in row["condition"]:
                    stock = initial_outputs(row)
                    if stock is not None:
                        member["condition"] = {**member["condition"], "initial_available_outputs": stock}
                        refs = member["refs"]
                        member["refs"] = {**refs, "condition": {**refs["condition"],
                            "initial_available_outputs": refs["condition"]["starting_stock"]}}
                terminal = value.get("terminal_result", {})
                if terminal.get("kind") == "terminal_feedback":
                    member["terminal_feedback"] = {k: row["terminal_result"][k] for k in terminal["value"]}
        label = "effect" if effect_mode else "outcome"
        tasks.append({"id": f"{instance}-{n:03}", "event": leaf["event"], label: value,
                      "evidence": evidence})
        if outcomes:
            cases = {row["case"] for row in rows}
            tasks[-1]["case_outcomes"] = [result for result in outcomes if result["case"] in cases]
        if schema in PUBLIC_SCHEMAS:
            tasks[-1]["schema"] = schema
            tasks[-1]["state_types"] = rows[0].get("state_types", {})
    return tasks


def l1_reuse_plan(rows, data, instance):
    """Match archived cards to current buckets; changed membership requires a new skill."""
    section = action_section(data, instance)
    excluded = {(r["case"], r["action_id"]) for key in ("completion_steps", "protocol_steps")
                for r in section.get(key, [])}
    retained = []
    archived = False
    for row in rows:
        members = row["bucket"]["evidence"]
        current = [m for m in members if (m["case"], m["action_id"]) not in excluded]
        changed = len(current) != len(members)
        archived |= changed
        if current:
            retained.append((row, current, changed))
    if archived and [r["bucket"]["id"] for r in rows] != [f"{instance}-{i:03}" for i in range(1, len(rows) + 1)]:
        raise ValueError("Invalid archived L1 bucket IDs")
    tasks = build_tasks(data, instance)
    if len(retained) != len(tasks):
        raise ValueError("L1 cards do not match the supplied buckets")
    plan = []
    for task, (row, members, changed) in zip(tasks, retained):
        bucket = row["bucket"]
        if archived:
            task = {**task, "id": bucket["id"]}
        expected = dict(task)
        if excluded and "case_outcomes" not in bucket:
            expected.pop("case_outcomes", None)
        if {**bucket, "evidence": members} != expected:
            raise ValueError("L1 cards do not match the supplied buckets")
        plan.append((task, None if changed else row))
    return plan


def generate_instance(inputs, instance, buckets, output, workers, model_factory, gpu, model_name, *, tasks=None,
                      predictive=False):
    system = (boolean_evidence.system(inputs.pyramid_context)
              if predictive and inputs.family == "boolean" else system_message(inputs))
    source = buckets.read_bytes()
    source_hash = hashlib.sha256(source).hexdigest()
    from .effect_buckets import for_family
    if tasks is None:
        data = for_family(json.loads(source), inputs.family)
        tasks = build_tasks(data, instance)
    root = output / instance
    root.mkdir(parents=True, exist_ok=True)
    prompt_path = root / "system_prompt.txt"
    if prompt_path.exists() and prompt_path.read_text() != system["content"]:
        raise ValueError("Use a fresh output directory for a different system prompt.")
    manifest = root / "manifest.json"
    version = prompt_version(inputs.family, tasks)
    free_text = predictive and inputs.family == "boolean"
    decode = boolean_evidence.skill_text if free_text else model_skill
    if free_text:
        version = "boolean_correct_predict_text_v3"
    if predictive and inputs.family == "multi_select":
        version = "multi_select_reward_predict_v1"
    if predictive and inputs.family == "dependency":
        version = "dependency_inventory_predict_v3"
    if predictive and inputs.family == "state_prediction":
        version = "state_transition_predict_v3"
    previous = json.loads(manifest.read_bytes()) if manifest.exists() else {}
    if previous and previous.get("prompt_version", "legacy") != version:
        raise ValueError("Use a fresh output directory for a different prompt version.")
    if previous and (previous["source_sha256"], previous["model"], previous["gpu"]) != (
            source_hash, model_name, gpu):
        raise ValueError("Use a fresh output directory for different buckets.")
    prompt_path.write_text(system["content"])
    dump(manifest, dict(source_sha256=source_hash, prompt_version=version,
         system_sha256=hashlib.sha256(system["content"].encode()).hexdigest(), buckets=len(tasks),
         steps=sum(len(task["evidence"]) for task in tasks),
         model=model_name, gpu=gpu, settings=vars(model_factory(root).settings)))
    def generate(bucket):
        folder = root / bucket["id"]
        folder.mkdir(exist_ok=True)
        messages = bucket_messages(system, bucket, family=inputs.family, predictive=predictive,
                                   compact=predictive, instance=instance)
        if (folder / "skill.json").is_file():
            old = json.loads((folder / "skill.json").read_bytes())
            if old["bucket"] != bucket or json.loads((folder / old["attempt"] / "calls/000001/request.json").read_bytes())["messages"] != messages:
                raise ValueError("Bucket or prompt changed in existing output")
            final = folder / old["attempt"] / "calls/000001/final.txt"
            raw = final.read_bytes().decode("utf-8") if free_text else final.read_text(encoding="utf-8")
            if old["skill"] != decode(raw):
                raise ValueError("Saved skill differs from its verified model response")
            return old
        try:
            attempt = "attempt-" + str(1 + len(list(folder.glob("attempt-*"))))
            model = model_factory(folder / attempt)
            raw = model.generate(messages, model.settings.extraction_tokens,
                dict(endpoint="extraction", phase="bucket_skill", instance=instance, bucket=bucket["id"]),
                response_format=None if free_text else SKILL_FORMAT).skill()
            record = dict(bucket=bucket, attempt=attempt, skill=decode(raw))
            dump(folder / "skill.json", record)
            print(bucket["id"], "saved", flush=True)
            return record
        except Exception as exc:
            print(bucket["id"], repr(exc), flush=True)
            return None
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(generate, tasks))
    if any(row is None for row in results):
        raise RuntimeError("Some buckets are incomplete; inspect the log and run again to resume.")
    dump(root / "skills.json", results)
