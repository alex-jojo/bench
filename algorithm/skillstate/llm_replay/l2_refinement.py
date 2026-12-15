"""Propose, directly verify and refine SkillState policies on public histories."""
import hashlib
import json
from functools import partial

from .. import boolean_evidence, transition_evidence
from ..python_replay.bucket_skills import dump
from ..python_replay import l2_refinement as baseline
from ..python_replay.task_effects import DELTA_INSTRUCTION, PUBLIC_SCHEMAS, SEMANTIC_SCHEMA, SEMANTIC_SCHEMAS
from . import action_rules, boolean_policy, dependency_conditions, group_refinement as grouped, selection_policy
from .event_family import rule_action
from .replay import FILTERED_JUDGE, JUDGE, summarize, verify


CHECK_L1 = """First check for conflicts among the L1 skills. Where their conditions
overlap, can their predictions all be true?

Treat each skill as a hypothesis. Check its claims against the original
training triples (input or state, action, observed result), even when the
skills agree. If a skill contradicts the training evidence, trust the
recorded result. Describe any remaining uncertainty in unresolved."""

PROTOCOL = "direct_llm_rule_record_v1"
REFLECT = """Revise the candidate using the independent LLM verdicts for every rule
on every public training action. Use rule_counts and verification_by_event
to locate gaps. Read all L1 cards alongside the judge's reasons and the original public evidence.
Preserve supported conditions unless a specific counterexample justifies
a change. Narrow or split rules with conflicts. An unknown on a different
event or a false condition is expected and does not justify changing the rule.
When no rule explains a record, add a branch only if the evidence supports it.
Use pre-action facts for conditions. Check earlier support_regressions. Do not
use priority to hide a contradicted rule. Return the complete revised policy
with stable IDs and updated unresolved items. Cite relevant buckets for each
rule and identify specific untested conditions with the prefix "Untested condition: ".
""" + baseline.SCOPE_INSTRUCTIONS + baseline.LEGACY_INVENTORY


def support_regressions(previous, current):
    old_rules = {r["id"]: r for r in previous["policy"]["rules"]}
    new_rules = {r["id"]: r for r in current["policy"]["rules"]}
    lost = {}
    for old, new in zip(previous["report"]["records"], current["report"]["records"], strict=True):
        if old["record_id"] != new["record_id"]:
            raise ValueError("Candidate reports refer to different training records")
        if old["verdict"] == "support" and new["verdict"] != "support":
            for answer in old["assessments"]:
                if answer["verdict"] == "support":
                    lost.setdefault(answer["rule_id"], {})[old["record_id"]] = new["verdict"]
    return [{"rule_id": rid, "previous_rule": old_rules[rid], "current_rule": new_rules.get(rid),
             "lost_records": records} for rid, records in lost.items()]


def restore_exact_events(previous, current, cards, records):
    # The baseline proposes a hybrid of two verified policies by event. A
    # direct judge sees one rule at a time, including out-of-scope rules.
    # Reassemble whole rule columns so each reason belongs to the selected rule.
    hybrid = baseline.restore_exact_events(previous, current, cards)
    if hybrid is None:
        return None
    rules = hybrid["policy"]["rules"]
    selected = []
    for rule in rules:
        version = previous if rule["event"] in hybrid["restored_events"] else current
        index = version["policy"]["rules"].index(rule)
        selected.append([r["assessments"][index] for r in version["report"]["records"]])
    assessments = {r["record_id"]: [col[i] for col in selected] for i, r in enumerate(records)}
    report = summarize(records, [r["id"] for r in rules], assessments)
    policy = baseline.verified_policy(hybrid["policy"], baseline.verification_by_event(report))
    return {**hybrid, **report["counts"], "policy": policy, "report": report}


def reflection_payload(inputs, instance, policy, report, cards, model, summary, regressions, instruction, outcomes=()):
    lost = {key for entry in regressions for key in entry["lost_records"]}
    failures = [row for row in report["records"] if row["verdict"] != "support"]
    failures.sort(key=lambda r: (r["record_id"] not in lost, r["verdict"] != "conflict"))
    payload = {"candidate": policy, "verification_counts": report["counts"], "verification_by_event": summary,
               "rule_counts": report["rule_counts"], "support_regressions": regressions, "failures": [],
               "trajectories": {}, "l1_cards": cards, "deferred_record_ids": [r["record_id"] for r in failures]}
    if outcomes:
        payload["case_outcomes"] = outcomes
    for row in failures:
        case = row["source"]["case"]
        from ...skill_state import training_text
        trial = {**payload, "failures": [*payload["failures"], row],
                 "trajectories": {**payload["trajectories"], case: training_text(inputs, instance, case)},
                 "deferred_record_ids": [k for k in payload["deferred_record_ids"] if k != row["record_id"]]}
        if model.counter(baseline.messages(inputs.pyramid_context, instruction, trial)) + 4096 <= model.settings.context_window:
            payload = trial
    if failures and not payload["failures"]:
        raise ValueError("A complete verification failure and its trajectory exceed the context window")
    return payload


def refine(inputs, instance, rows, data, folder, factory, workers, max_reflections=3, *, l1_verification=None):
    cards, evidence, records = baseline.prepare(rows, data, instance)
    return refine_group(inputs, instance, cards, evidence, records, data.get("schema"), folder,
                        factory, workers, max_reflections, l1_verification=l1_verification)


def refine_group(inputs, instance, cards, evidence, records, bucket_schema, folder, factory, workers,
                 max_reflections, *, family=None, proposal_only=False, l1_verification=None):
    field_repair = None
    evidence_format = "unique_pre_action_states_with_l1_skills_v2"
    evidence_guide = baseline.STATE_EVIDENCE
    compact = False
    if proposal_only and (family is None or max_reflections):
        raise ValueError("Proposal-only publication requires one action without reflections")
    boolean = proposal_only and family == "submitted:*" and inputs.family == "boolean"
    if boolean:
        prefix = instance[:-2]
        labels = inputs.training(instance)[0]["initial_observation"]["options"]
        schema, validate = boolean_policy.proposal(prefix, cards, labels)
        evidence = boolean_policy.evidence(cards, records, labels)
        evidence_format = "boolean_submission_buckets_v1"
        evidence_guide = ""
        proposal, reflection = boolean_policy.PROPOSE + "\n" + boolean_policy.syntax(prefix), None
        field_repair = partial(boolean_policy.repair, inputs.pyramid_context, prefix, evidence)
        protocol, judge = selection_policy.BOOLEAN_VERSION, None
    elif family is None:
        schema = baseline.scoped_policy_schema(cards)
        validate = lambda value: baseline.validate_policy(baseline.scope_candidate_priorities(value), cards)
        proposal, reflection = baseline.PROPOSE, REFLECT
        protocol, judge = PROTOCOL, JUDGE
    else:
        action = partial(rule_action, selection=proposal_only)
        event = action(records[0])
        if any(baseline.encode(action(r)) != baseline.encode(event) for r in records):
            raise ValueError("Each refinement group must contain exactly one concrete action")
        evidence = {**evidence, "action": event}
        proposal = action_rules.PROPOSE + baseline.LEGACY_INVENTORY
        source = records[0]["source"]
        tool = event.get("tool") if isinstance(event, dict) else None
        if proposal_only:
            protocol, _ = selection_policy.publication(
                inputs.family, instance, tool=tool, skill_schema=getattr(inputs, "skill_schema", ""))
            judge = None
            compact = protocol in (selection_policy.SELECTION_VERSION, selection_policy.VERSION,
                                   selection_policy.OPTION_VERSION)
        else:
            protocol, judge = action_rules.PROTOCOL, FILTERED_JUDGE + "\n" + action_rules.JUDGE
        if compact:
            proposal = action_rules.NO_REPLAY_PROPOSALS.get((instance[:-2], tool))
            if proposal is None:
                raise ValueError("Expected a multi-select decision")
        elif source.get("family", getattr(inputs, "family", None)) == "multi_select" and isinstance(tool, str):
            proposal = action_rules.SELECTION_PROPOSALS.get((instance[:-2], tool), proposal)
        reflection = action_rules.REFLECT + baseline.LEGACY_INVENTORY
        check_condition = None
        prepare_branches = None
        if proposal_only and inputs.family == "state_prediction":
            event = transition_evidence.action_name(event)
            proposal = transition_evidence.PROPOSE
            evidence_guide = transition_evidence.guide(instance)
            evidence = transition_evidence.proposal_evidence(event, cards, records)
            evidence_format = "one_step_transitions_with_l1_skills_v1"
        elif protocol == selection_policy.SELECTION_VERSION:
            check = selection_policy.condition_check(records, evidence)
            prepare_branches = partial(action_rules.prepare_branches, check=check)
            field_repair = partial(action_rules.repair_conditions, inputs.pyramid_context,
                                   selection_policy.REPAIR, evidence)
        elif source.get("family") == "dependency":
            check = dependency_conditions.condition_check(records, evidence)
            if proposal_only:
                proposal = dependency_conditions.PROPOSE
                calls = dependency_conditions.operation_receipts(records)
                evidence.update(operation_receipts=calls, inventory_counts=dependency_conditions.inventory_counts(calls))
                prepare_branches = partial(action_rules.prepare_branches, check=check)
                field_repair = partial(dependency_conditions.repair_conditions, inputs.pyramid_context, evidence)
            else:
                check_condition = check
            proposal += dependency_conditions.INSTRUCTION
            reflection += dependency_conditions.INSTRUCTION
        elif event != source["event"] and tool == "write_section":
            proposal += "\n" + action_rules.OL_BINDING
            reflection += "\n" + action_rules.OL_BINDING
        schema = action_rules.policy_schema(event, cards)
        validate = action_rules.validator(schema, check_condition=check_condition, prepare_branches=prepare_branches)
        if any('evidence_scope' in card for card in cards):
            scope = ("\nFor a card with evidence_scope, its text summarizes source_card_count records. "
                     "Only group_record_ids are replayed for this action. Use those records for group-level claims.")
            proposal += scope
            reflection += scope
    outcomes = evidence.get("case_outcomes", [])
    if outcomes:
        proposal += "\n" + baseline.outcome_instruction(outcomes)
        reflection += "\n" + baseline.outcome_instruction(outcomes)
    if bucket_schema in PUBLIC_SCHEMAS and not boolean:
        instructions = ("\nUse opening facts and the recorded pre-action state. State paths use zero-based JSON "
                        "Pointers. Predict supported channels independently. Missing fields are unknown.")
        if bucket_schema in SEMANTIC_SCHEMAS:
            instructions += (" Predict the task-level event and effect shared by the bucket. Raw evidence can differ "
                             "across members. A level_delta lists signed changes in tank order. A permutation lists "
                             "the zero-based input slot for each output slot.")
        if bucket_schema == SEMANTIC_SCHEMA:
            instructions += DELTA_INSTRUCTION
        proposal = proposal.replace(baseline.LEGACY_INVENTORY, instructions)
        reflection = reflection.replace(baseline.LEGACY_INVENTORY, instructions)
    if compact:
        proposal += "\n\n" + selection_policy.INSTRUCTION
        if protocol == selection_policy.SELECTION_VERSION:
            proposal += "\n" + selection_policy.CONDITIONS
    if proposal_only:
        proposal = CHECK_L1 + "\n\n" + proposal
    if not 0 <= max_reflections <= 3:
        raise ValueError("At most three reflection rounds are supported")
    folder.mkdir(parents=True, exist_ok=True)
    signature = hashlib.sha256(json.dumps([protocol, judge, REFLECT, bucket_schema, cards, evidence, records, inputs.pyramid_context, max_reflections],
                                        sort_keys=True).encode()).hexdigest()
    if l1_verification:
        signature = hashlib.sha256((signature + l1_verification["input_sha256"]).encode()).hexdigest()
    if family is not None:
        signature = grouped.signature(signature, family, proposal, reflection, schema, factory, folder,
                                      evidence_guide=evidence_guide)
    manifest = folder / "refinement.json"
    if manifest.exists() and json.loads(manifest.read_bytes())["input_sha256"] != signature:
        raise ValueError("Use a fresh output directory for changed refinement inputs")
    if (folder / "SKILL.md").exists() and not manifest.exists():
        raise ValueError("Use a fresh output directory for the refinement workflow")
    dump(manifest, {"input_sha256": signature, "verification_protocol": None if proposal_only else protocol,
                    **({"l1_verification": l1_verification} if l1_verification else {}),
                    "max_reflections": max_reflections,
                    "proposal_evidence_format": evidence_format,
                    "record_count": len(records), "selection": ["first proposal"] if proposal_only else
                    ["support descending", "conflict ascending", "round ascending"]})
    if boolean:
        prompt = boolean_evidence.messages(inputs.pyramid_context, proposal, evidence)
    else:
        prompt = baseline.messages(inputs.pyramid_context, proposal + "\n\n" + evidence_guide, evidence, compact=True)
    regression_check = support_regressions if family is None else grouped.pair_regressions
    candidates = []
    stopped = {}
    request_pool = getattr(factory, 'request_pool', None)
    for round_id in range(max_reflections + 1):
        current = folder / f"round-{round_id}"
        try:
            propose = partial(baseline.request, factory, current / "candidate", prompt, schema, validate,
                              {"endpoint": "extraction", "phase": "propose" if round_id == 0 else "reflection",
                               "instance": instance, "round": round_id}, candidate_cards=cards,
                              field_repair=field_repair)
            policy = propose() if request_pool is None else request_pool.submit(propose).result()
        except baseline.InvalidCandidate as exc:
            if not candidates:
                raise
            stopped = {"rejected_round": round_id, "stop_reason": str(exc)}
            print(instance, "rejected round", round_id, str(exc), flush=True)
            break
        dump(current / "candidate.json", policy)
        if proposal_only:
            if boolean:
                text = boolean_policy.render(policy)
            else:
                text = selection_policy.render(policy) if compact else action_rules.render(policy, cards)
            return selection_policy.publish(folder, policy, records, text)
        report = verify(inputs.pyramid_context, policy, records, factory, current / "replay", instance, workers,
                        branched=family is not None)
        dump(current / "verification.json", report)
        summary = baseline.verification_by_event(report)
        checked_policy = baseline.verified_policy(policy, summary) if family is None else policy
        candidate = {"round": round_id, **report["counts"], "policy": checked_policy, "report": report}
        regressions = regression_check(candidates[-1], candidate) if candidates else []
        candidate["regressions"] = regressions
        dump(current / "support-regressions.json", regressions)
        candidates.append(candidate)
        print(instance, "round", round_id, report["counts"], flush=True)
        if report["counts"]["support"] == len(records) or round_id == max_reflections:
            break
        model = factory(current / "count")
        if family is None:
            payload = reflection_payload(inputs, instance, checked_policy, report, cards, model,
                                         summary, regressions, reflection, outcomes)
        else:
            payload = grouped.reflection_evidence(inputs.pyramid_context, checked_policy, report, cards,
                                                   model, summary, regressions, reflection, family, outcomes)
            dump(current / "reflection-input.json", payload)
        prompt = baseline.messages(inputs.pyramid_context, reflection, payload)
    alternatives = []
    for previous, candidate in zip(candidates, candidates[1:]):
        if family is None and candidate["regressions"]:
            repaired = restore_exact_events(previous, candidate, cards, records)
            if repaired:
                repaired["regressions"] = support_regressions(previous, repaired)
                alternatives.append(repaired)
    options = candidates + alternatives
    best = max(options, key=lambda c: (c["support"], -c["conflict"], -c["round"]))
    if family is not None or "restored_events" in best:
        dump(folder / "selected-verification.json", best["report"])
        dump(folder / "selected-policy.json", best["policy"])
    published = best["policy"]
    if family is not None:
        published, withheld = action_rules.operational_policy(best, candidates)
        dump(folder / "operational-policy.json", published)
        dump(folder / "withheld-branches.json", withheld)
    dump(folder / "selection.json", {**stopped, "selected_round": best["round"], "records": len(records),
         "restored_events": best.get("restored_events", []), "restored_from_round": best.get("restored_from_round"),
         "remaining_regressions": best["regressions"],
         "candidates": [{k: v for k, v in c.items() if k not in {"policy", "report", "regressions"}} for c in options]})
    target = folder / "SKILL.md"
    temporary = target.with_suffix(".tmp")
    text = baseline.render(published) if family is None else action_rules.render(published, cards)
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(target)
    return {**best, "operational_policy": published} if family is not None else best
