"""Native public openings, environments and graders for baseline comparisons."""
from functools import cached_property
import json

from skill_experiments.family_inputs import FamilyInputs, read
from skill_experiments.published_benchmarks import BOOL, DATA, load_adapter


CONTROLS = ("direct", "given_rules", "direct20")
METHODS = (*CONTROLS, "qwen_one", "trace2skill", "skillrefiner", "skillopt",
           "qwen_merge20", "bge_top5", "skillpyramid")
FAMILIES = ("boolean", "multi_select", "state_prediction", "dependency")


def adapter_family(adapter):
    if getattr(adapter, "bool_protocol", False) and adapter.name in ("mail", "mail_mixed"):
        return "boolean"
    return {"pr01_suite": "multi_select", "puzzle": "state_prediction",
            "workflow_dependency": "dependency"}.get(adapter.name)


def adapter_reference(adapter, instance, method):
    if method == "direct20":
        return adapter.experiences(instance)
    if method == "given_rules":
        if adapter.name == "workflow_dependency":
            from workshop_suite12_gpu6_20261109_v1.driver import correct_rules
            return correct_rules(adapter, instance)
        return adapter.complete_rules(instance)
    return ""


class Suite:
    def __init__(self, family, instance, *, protocol=None, adapter=None):
        self.family, self.instance = family, instance
        self.adapter = adapter
        if family == "boolean":
            env = next((env for env, prefix in BOOL.items() if instance.startswith(prefix)), None)
            if env is None or protocol is not None:
                raise ValueError(f"Unknown Boolean suite or protocol: {instance}, {protocol}")
            self.adapter = adapter or load_adapter(env, DATA[env])
            if instance not in self.adapter.instances():
                raise ValueError(f"Unknown Boolean instance: {instance}")
            self.prefix = BOOL[env]
            self.protocol = "classification"
        else:
            self.inputs = FamilyInputs(family, instance, protocol=protocol)
            self.prefix = self.inputs.prefix
            self.protocol = self.inputs.protocol or family
            if family == "multi_select" and self.protocol == "interactive":
                from experiments.four_systems.experiment import Env
                self.interactive = Env(instance, review=adapter)
            elif self.prefix in ("W", "P"):
                env = "puzzle" if self.prefix == "P" else "workflow"
                self.adapter = adapter or load_adapter(env, DATA[env])

    def refinement_adapter(self, folder):
        """Select a trusted producer from the dataset and the published seed."""
        adapter = self.adapter
        if self.prefix == "PR" and self.protocol == "interactive" and adapter is None:
            adapter = self.interactive.review
        if adapter is not None and hasattr(adapter, "seed"):
            # Board and supplier review also have a family-wide training launcher.
            if self.prefix not in ("P", "PR") or adapter.seed().encode() == (folder / "inputs/seed_skill.md").read_bytes():
                return adapter
        if self.family == "boolean":
            from skill_experiments.bool_skills import evidence
            return evidence(self.instance)
        if self.family == "multi_select":
            if self.protocol == "interactive":
                from experiments.four_systems.native_methods import PolicyInputs
                return PolicyInputs(self.interactive)
            from experiments.selection.native_methods import PolicyInputs
            return PolicyInputs(self.inputs.selection)
        if self.family == "state_prediction":
            from skill_experiments.family_inputs import StateRefinementInputs
            return StateRefinementInputs(self.family, self.instance)
        if self.prefix == "CU":
            from component_upgrade_env.skill_adapter import ComponentAdapter
            return ComponentAdapter(self.inputs)
        if self.family == "dependency" and self.prefix in ("R", "FP"):
            from skill_experiments.family_inputs import DependencyRefinementInputs
            return DependencyRefinementInputs(self.family, self.instance)
        raise ValueError(f"No published SkillRefiner training profile for {self.family}/{self.instance}")

    @cached_property
    def questions(self):
        iid = self.instance
        if self.protocol == "interactive":
            rows = self.interactive.tests
        elif self.adapter is not None:
            rows = self.adapter.questions(iid)
        elif self.family == "state_prediction" or self.protocol == "selection":
            return dict.fromkeys(self.inputs.public_cases())
        elif self.prefix == "R":
            from report_refresh_env.grouped import GroupedSuite
            self.ledger = GroupedSuite()
            rows = self.ledger.questions(iid)
        elif self.prefix == "FP":
            from floor_plan_env.protocol import cases_for
            return dict.fromkeys(cases_for(iid))
        else:
            from component_upgrade_env.install_dataset import ORDERS
            rows = ORDERS[iid]
        key = "work_order_id" if self.prefix == "CU" else "id"
        questions = {row[key]: row for row in rows}
        if len(questions) != len(rows):
            raise ValueError(f"Duplicate case ID for {iid}")
        return questions

    def session(self, case):
        row = self.questions[case]
        if self.adapter is not None:
            return self.adapter.session(self.instance, row)
        if self.family != "dependency":
            return None
        if self.prefix == "R":
            return self.ledger.session(self.instance, row)
        if self.prefix == "FP":
            from floor_plan_env.protocol import ProtocolOrder
            return ProtocolOrder(self.instance, case)
        from component_upgrade_env.installation import Episode
        return Episode(row)

    @cached_property
    def public(self):
        return self.inputs.public_cases()

    @cached_property
    def rule_questions(self):
        return self.inputs.prediction_cases(given_rules=True)

    def opening(self, case, method, skill, session):
        iid, row = self.instance, self.questions[case]
        kind = {"direct": "none", "given_rules": "rules", "direct20": "experiences"}.get(method, "skill")
        if self.protocol == "interactive":
            env = self.interactive
            context = env.rules() if kind == "rules" else skill
            return env.case_opening(row, method, context, show_step_rewards=False)
        if self.protocol == "selection":
            from multi_select import messages
            return messages(iid, case, method if method in CONTROLS else "skill", skill=skill or None)
        if self.family == "boolean" and self.prefix != "MX" and method in CONTROLS:
            if self.prefix == "CO":
                from code_review_routing_pilot.episode import mixed_messages
                return mixed_messages(iid, case, method, balanced=True)
            if self.prefix == "HT":
                from hotel_booking_env import messages
                return messages(row, iid, method)
            from order_checkout_env.environment import OrderEnvironment
            return OrderEnvironment(iid, case, method, data_dir=self.adapter.data).messages()
        if self.adapter is not None:
            context = skill if kind == "skill" else adapter_reference(self.adapter, iid, method)
            return session.messages(kind, context)
        if self.family == "state_prediction":
            if kind == "rules":
                return self.rule_questions[case]
            if kind == "experiences":
                return self.inputs.history_messages(case)
            if kind == "skill":
                return self.inputs.skill_messages(case, self.public[case], skill)
            return self.public[case]
        # Reuse exactly the same serialized openings as the family extraction and retrieval runners.
        if kind == "none":
            return self.public[case]
        if kind == "experiences":
            return self.inputs.history_messages(case)
        if kind == "skill":
            return self.inputs.skill_messages(case, self.public[case], skill)
        if self.prefix == "CU":
            from component_upgrade_env.installation import messages
            rules = messages(row, "given_rules")
        else:
            text = session.reference() if self.prefix == "FP" else self.ledger.reference(iid, "workshop")
            rules = session.messages("rules", text)
        return [self.public[case][0], rules[1]]

    @cached_property
    def state_answers(self):
        if self.prefix == "R":
            from rail_junction_env.counterfactual import answers
            return answers(self.instance)
        return read(self.inputs.history_path.parents[1] / "private/answers.json")

    def format_errors(self, steps, grade):
        """Count model turns that failed the native submission or tool-call contract."""
        if self.protocol == "selection":
            return int(grade["format_error"] is not None)
        if "format_valid" in grade:
            return int(not grade["format_valid"])
        if self.protocol == "interactive":
            errors = 0
            for turn in steps:
                receipt = turn["event"]
                if self.prefix == "PR":
                    receipt = receipt["observation"]
                    # submit_report can execute successfully with a malformed report body.
                    if receipt.get("accepted") and not grade["environment_result"]["valid_report_schema"]:
                        errors += 1
                        continue
                if not turn["usable"] or not receipt["ok"]:
                    errors += 1
            return errors
        if self.family == "dependency":
            invalid = {"invalid_action_format", "unavailable_tool", "invalid_arguments"}
            return sum(step["observation"]["operation"]["status"] in invalid for step in steps)
        return sum(step["parse_error"] is not None for step in steps)

    def single_grade(self, case, final):
        if self.protocol == "selection":
            from multi_select import score
            return score(self.instance, case, final)
        expected = self.state_answers[case]
        if self.prefix == "R":
            from rail_junction_env.scoring import grade
            result = grade(final, expected)
            return dict(result, success=result["strict_correct"])
        from state_transition_protocol import strict_json
        try:
            answer = strict_json(final)
        except (TypeError, ValueError, RecursionError):
            answer = None
        if self.prefix == "TK":
            from tank_env.public import valid_submission
            valid = valid_submission(answer)
        else:
            from queue_editor_env.public import valid_submission
            before = json.loads(self.public[case][1]["content"])["before"]
            valid = valid_submission(answer, before)
        return {"success": bool(valid and answer["next_state"] == expected), "format_valid": valid}
