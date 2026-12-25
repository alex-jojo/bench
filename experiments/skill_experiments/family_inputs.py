"""Public induction evidence and held-out prompts for the four benchmark families."""
from functools import cached_property
import json
from pathlib import Path
import re

from . import boolean_inputs, bool_protocol
from .public_rules import with_public_rules
from .execution_reference import with_reference
from .adapters import jsonl
from .induction_prompts import induction_system
from .case_queries import puzzle_text, selection_query


ROOT = Path(__file__).resolve().parents[2]
WORKSHOP = ROOT / "storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data"
FAMILIES = {
    "boolean": tuple(bool_protocol.INPUT_FIELDS),
    "multi_select": ("GB", "PR", "MR", "OL"),
    "dependency": ("W", "R", "CU", "FP"),
    "state_prediction": ("P", "TK", "Q", "R"),
}


# Both the ledger and the railway use R01-R12. Route by family as well as prefix.
INDUCTION_CONTEXT = {
    ("dependency", "FP"): (
        "Infer the processing dependencies and publication requirements from the work orders. "
        "A step earns reward 1 for completing a required operation or an accepted publication. "
        "Other actions earn 0, even if processing succeeded. The cumulative process_score divides "
        "earned points by the number of initially missing required operations plus one. "
        "Use outcome.task_success to check whether the final delivery was accepted."
    ),
    ("dependency", "R"): (
        "Use the work order and tool descriptions in the public interface to infer processing "
        "dependencies and publication requirements. Read each action with its receipt and step reward. "
        "Use terminal.task_success to identify an accepted report. A failed publication can follow "
        "successful processing steps."
    ),
    ("state_prediction", "TK"): (
        "Use the public valve assignments and comparison criteria. Infer the four simultaneous level changes "
        "for each valve and comparison from the recorded before and after levels."
    ),
    ("state_prediction", "Q"): (
        "Use inspection_colors and the ordered card IDs in the public interface and histories. "
        "Compare each queue before and after the recorded key press, including unchanged queues. "
        "The terminal reward records whether the queue reached the goal within the budget. "
        "Transitions in failed episodes are also evidence of the key's effect."
    ),
    ("state_prediction", "R"): (
        "Use inspection_pairs in the public interface. Compare the sets of undirected tracks before "
        "and after each recorded key press, including unchanged maps. The terminal reward records "
        "whether the map reached the goal within the budget. Transitions in failed episodes are "
        "also evidence of the button's effect."
    ),
}


def read(path):
    return json.loads(path.read_bytes())


def chat(system, payload):
    return [{"role": "system", "content": system},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=False, separators=(",", ":"))}]


class FamilyInputs:
    def __init__(self, family, instance, *, protocol=None):
        match = re.fullmatch(r"([A-Z]+)(0[1-9]|1[0-2])", instance)
        if match and match[1] in FAMILIES.get(family, ()):
            self.prefix = match[1]
        else:
            raise ValueError(f"Unknown {family} instance: {instance}")
        self.family, self.instance = family, instance
        if protocol is not None and (family != "multi_select" or protocol not in ("interactive", "selection")):
            raise ValueError("Choose interactive or selection for a multi-select family")
        if family == "multi_select" and protocol is None:
            from multi_select import DEFAULT_PROTOCOL
            protocol = DEFAULT_PROTOCOL
        self.protocol = protocol
        if family == "boolean":
            self.skill_schema = bool_protocol.SKILL_SCHEMA
            return
        self.skill_schema = f"{family}/{self.prefix}/qwen-trajectories-v1"
        if family == "dependency" and self.prefix == "FP":
            self.skill_schema += "/process-feedback-v2"
        if family == "multi_select" and self.prefix == "OL":
            from onboarding_letter_env.transcript import HISTORY_VERSION
            self.skill_schema += "/section-ids-v3/" + HISTORY_VERSION
        if family == "multi_select" and self.prefix == "MR":
            from meeting_room_env.core import VERSION
            from meeting_room_env.transcript import HISTORY_VERSION
            self.skill_schema += "/" + VERSION + "/" + HISTORY_VERSION
        if family == "state_prediction" and self.prefix == "R":
            self.skill_schema += "/counterfactual-v2"
        if self.protocol:
            self.skill_schema += "/" + self.protocol

    def instances(self):
        return (self.instance,)

    @staticmethod
    def training_id(row):
        return row["id"]

    @cached_property
    def boolean_evidence(self):
        return boolean_inputs.native_evidence(self.instance)

    @cached_property
    def _boolean_observations(self):
        return boolean_inputs.public_observations(self.instance, self.boolean_evidence)

    @cached_property
    def _boolean_observations_by_message(self):
        return {messages[1]["content"]: self._boolean_observations[qid]
                for qid, messages in self.public_cases().items()}

    @cached_property
    def history_path(self):
        iid = self.instance
        if self.family == "boolean":
            # Native readers handle the per-instance paths and shared hotel collection.
            return None
        if self.family == "multi_select":
            from multi_select import instance_dir
            return instance_dir(iid) / "public/training/trajectories.jsonl"
        if self.family == "dependency":
            if self.prefix == "W":
                return WORKSHOP / "public/instances" / iid / "TRAINING20.jsonl"
            if self.prefix == "R":
                return ROOT / "tasks/dependency/grouped-ledger/source/data/grouped_training_v10/public/instances" / iid / "TRAINING20.jsonl"
            if self.prefix == "FP":
                return ROOT / "tasks/dependency/floor-plan/source/data/public/instances" / iid / "TRAINING20.jsonl"
            # The current CU runner generates deterministic public CPU replays.
            return None
        if self.prefix == "P":
            return ROOT / "storage/datasets/puzzle12_short_v5" / iid / "public/training/learner_pack.json"
        task = {"TK": "tank", "Q": "queue-editor", "R": "rail-junction"}[self.prefix]
        return ROOT / "tasks/state_prediction" / task / "source/data" / iid / "public/histories.json"

    @cached_property
    def histories(self):
        if self.family == "boolean":
            return self.boolean_evidence.training(self.instance)
        path = self.history_path
        if path is None:
            from component_upgrade_env.install_dataset import training
            rows = training(self.instance)
        elif not path.is_file():
            raise ValueError(f"{self.family}/{self.instance} needs 20 public trajectories. Missing {path}")
        elif self.prefix == "P":
            rows = read(path)["trajectories"]
        elif self.prefix == "W":
            from workflow_dependency_env.adapter import SuiteAdapter
            rows = SuiteAdapter(WORKSHOP).training(self.instance)
        else:
            rows = jsonl(path) if path.suffix == ".jsonl" else read(path)
        if self.family == "state_prediction" and self.prefix == "R":
            from rail_junction_env.counterfactual import relabel_histories
            rows = relabel_histories(self.instance, read(path.with_name("inspection_pairs.json")), rows)
        if self.family == "dependency" and self.prefix == "R":
            from report_refresh_env.grouped import inventory_order
            rows = [{**row, "initial": inventory_order(row["initial"])} for row in rows]
        if len(rows) != 20:
            raise ValueError(f"{self.family}/{self.instance} needs 20 public trajectories, found {len(rows)} in {path}")
        ids = [row["id"] for row in rows]
        if (len(set(ids)) != 20 or any(not re.fullmatch(r"[A-Za-z0-9_-]+", ident) for ident in ids)
                or any(row.get("instance_id", self.instance) != self.instance for row in rows)):
            raise ValueError(f"Expected distinct instance-local trajectory IDs for {self.instance}")
        return sorted(rows, key=self.training_id)

    def training(self, instance):
        if instance != self.instance:
            raise ValueError(f"Expected {self.family}/{self.instance}")
        return self.histories

    @cached_property
    def selection(self):
        if self.protocol == "interactive":
            from experiments.four_systems.experiment import Env
        else:
            from experiments.selection.experiment import Env
        return Env(self.instance)

    @cached_property
    def instructions(self):
        if self.family == "dependency":
            if self.prefix == "W":
                from workflow_dependency_env.adapter import SuiteAdapter
                return SuiteAdapter(WORKSHOP).public_interface()
            if self.prefix == "CU":
                from component_upgrade_env.installation import COMMON_INSTRUCTIONS, TOOLS
                return {"tools": TOOLS, "common_instructions": COMMON_INSTRUCTIONS}
            if self.prefix == "R":
                from report_refresh_env.grouped import training_interface
                return training_interface()
            if self.prefix == "FP":
                from floor_plan_env.protocol import INSTRUCTIONS, TOOLS
                return {"common_instructions": INSTRUCTIONS, "tools": TOOLS}
        if self.prefix == "TK":
            from tank_env.public import PROTOCOL
            return {"protocol": PROTOCOL}
        if self.prefix == "Q":
            from queue_editor_env.public import public_context
            return public_context(self.instance)
        if self.family == "state_prediction" and self.prefix == "R":
            from rail_junction_env.prompts import BRANCH_GUIDE, map_rules
            from rail_junction_env.counterfactual import PAIRS
            return {"task": map_rules(),
                    "inspection_pairs": dict(PAIRS), "branch_guide": BRANCH_GUIDE}
        raise ValueError(f"No public training interface for {self.family}/{self.instance}")

    @cached_property
    def _state_sections(self):
        """Public task description and effect semantics, independent of any question or rule table."""
        if self.prefix == "TK":
            from tank_env.public import EFFECT_GUIDE
            return self.instructions["protocol"], EFFECT_GUIDE
        if self.prefix == "Q":
            from queue_editor_env.public import rearrangement_guide
            interface = self.instructions
            colors = "inspection_colors: " + json.dumps(interface["inspection_colors"], sort_keys=True)
            public = "\n\n".join((interface["protocol"], interface["branch_guide"], colors))
            return public, rearrangement_guide(self.instance)
        if self.prefix == "R":
            from rail_junction_env.prompts import EFFECT_GUIDE, map_context
            return map_context(self.instructions["inspection_pairs"]), EFFECT_GUIDE
        raise ValueError(f"Unsupported state interface for {self.instance}")

    def merge_context(self):
        if self.family == "boolean":
            return bool_protocol.training_context(self.prefix, self.histories)
        if self.family == "multi_select":
            from multi_select import learning_rules
            return learning_rules(self.instance, self.protocol, self.histories)
        if self.prefix == "W":
            from workflow_dependency_env.core import workshop_rules
            return workshop_rules()
        if self.prefix == "P":
            from state_prediction_env.puzzle_prompts import merge_context
            return merge_context(self.history_path.parents[2])
        if self.family == "state_prediction":
            return "\n\n".join(self._state_sections)
        return json.dumps(self.instructions, ensure_ascii=False, indent=2, sort_keys=True)

    def public_rules(self, instance):
        if instance != self.instance:
            raise ValueError(f"Expected {self.family}/{self.instance}")
        return self.merge_context()

    def induction_messages(self, instance, trace_id=None):
        messages = self._induction_messages(instance, trace_id)
        return with_public_rules(messages, self.pyramid_context)

    def _induction_messages(self, instance, trace_id):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [row for row in rows if row["id"] == trace_id]
            if not rows:
                raise ValueError(f"Unknown training trajectory: {trace_id}")
        if self.family == "boolean":
            return bool_protocol.induction_messages(self.prefix, rows)
        if self.family == "multi_select":
            return self.selection.induction(trace_id)
        if self.prefix == "W":
            from workflow_dependency_env.adapter import SuiteAdapter
            return SuiteAdapter(WORKSHOP).induction_messages(instance, trace_id)
        if self.prefix == "CU":
            from component_upgrade_env.install_dataset import induction_messages
            return induction_messages(rows)
        if self.prefix == "P":
            from state_prediction_env.puzzle_prompts import induction_messages
            return induction_messages(self.history_path.parents[2], trace_id)
        objective = INDUCTION_CONTEXT.get((self.family, self.prefix),
                                          "Use the public tools, work orders and recorded feedback to infer the instance rules.")
        system = induction_system(objective, single=trace_id is not None)
        if self.family == "state_prediction":
            return chat(self.merge_context() + "\n\n" + system, {"trajectories": rows})
        return chat(system, {"interface": self.instructions, "trajectories": rows})

    @cached_property
    def ledger(self):
        from report_refresh_env.grouped import public_interface
        return public_interface()

    def public_cases(self):
        cases = self._public_cases()
        if self.family in ("boolean", "multi_select", "state_prediction") or (
                self.family == "dependency" and self.prefix in ("W", "R", "CU")):
            # These native openings already include their public task instructions.
            return cases
        rules = self.public_rules(self.instance)
        return {qid: with_public_rules(messages, rules) for qid, messages in cases.items()}

    def _public_cases(self):
        iid = self.instance
        if self.family == "boolean":
            return {qid: bool_protocol.messages(self.prefix, obs) for qid, obs in self._boolean_observations.items()}
        if self.protocol == "interactive":
            env = self.selection
            return {q["id"]: env.case_opening(q, "direct", "", show_step_rewards=False)
                    for q in env.tests}
        if self.family == "multi_select":
            import multi_select
            rows = jsonl(multi_select.instance_dir(iid) / "public/test/questions.jsonl")
            return {q["id"]: multi_select.messages(iid, q["id"]) for q in rows}
        if self.family == "dependency":
            return self.dependency_cases()
        return self.prediction_cases()

    def prediction_cases(self, *, given_rules=False):
        """Render the state suite opening; instance metadata lives only in the system prefix."""
        if self.family != "state_prediction":
            raise ValueError("Expected a state prediction instance")
        iid = self.instance
        if self.prefix == "P":
            from state_prediction_env import puzzle_prompts
            from state_prediction_env.dataset import PuzzleDataset
            data = self.history_path.parents[2]
            rules = puzzle_prompts.rule_context(data) if given_rules else ""
            return {q["id"]: puzzle_prompts.messages_for(data, q["id"], rules) for q in PuzzleDataset(data).questions()}
        # Each native prediction renderer already inserts the effect guide after REFERENCE_GUIDE.
        public, _ = self._state_sections
        if self.prefix == "R":
            from rail_junction_env.counterfactual import questions
            from rail_junction_env.prompts import prediction_messages
            pairs = self.instructions["inspection_pairs"]
            extra = {}
            if given_rules:
                from rail_junction_env.run_baselines import instance_rules
                extra["rules"] = instance_rules(iid, pairs)
            return {stimulus: prediction_messages({"before": q["before"], "action": q["action"], **extra},
                                                  environment=public) for stimulus, q in questions(iid).items()}
        rows = read(self.history_path.with_name("questions.json"))
        if self.prefix == "TK":
            from tank_env.public import PredictionSession
            condition = "given_rules" if given_rules else "direct"
            result = {}
            for q in rows:
                prompt = PredictionSession(q).initial(condition)
                system = prompt.pop("protocol")
                result[q["id"]] = chat(system + "\n\n" + prompt.pop("instruction"), prompt)
            return result
        from queue_editor_env.public import PredictionSession
        extra = {}
        if given_rules:
            from queue_editor_env.engine import given_rules_context
            extra["rules"] = given_rules_context(iid)["rules"]
        result = {}
        for q in rows:
            prompt = PredictionSession(q).initial()
            for field in self.instructions:
                del prompt[field]
            system = "\n\n".join((public, prompt.pop("effect_guide"), prompt.pop("instruction")))
            result[q["id"]] = chat(system, {**prompt, **extra})
        return result

    def history_messages(self, case):
        if self.family == "boolean":
            return bool_protocol.messages(self.prefix, self._boolean_observations[case], "experiences", self.histories)
        if self.protocol == "interactive":
            env = self.selection
            return env.case_opening(env.test_case(case), "direct20", "", show_step_rewards=False)
        if self.protocol == "selection":
            from multi_select import messages
            return messages(self.instance, case, "direct20")
        cases = self.public_cases()
        if case not in cases:
            raise ValueError(f"Unknown case {self.instance}/{case}")
        system, user = cases[case]
        payload = json.loads(user["content"])
        evidence = self.induction_messages(self.instance)[1]["content"]
        return chat(system["content"], with_reference(payload, "experiences", evidence))

    def dependency_cases(self):
        from report_refresh_env.protocol import messages
        iid = self.instance
        if self.prefix == "CU":
            from component_upgrade_env import install_dataset, installation
            return {q["work_order_id"]: installation.messages(q) for q in install_dataset.ORDERS[iid]}
        if self.prefix == "W":
            from workflow_dependency_env.core import opening_messages
            return {q["id"]: opening_messages(q["initial"])
                    for q in read(WORKSHOP / "evaluation" / iid / "QUESTIONS_12.json")}
        if self.prefix == "FP":
            orders = read(ROOT / "tasks/dependency/floor-plan/source/data/evaluation" / iid / "QUESTIONS_12.json")
        else:
            from report_refresh_env.grouped import inventory_order
            orders, = [rows for pair, rows in self.ledger["orders_by_pair"].items() if iid in pair.split("-")]
            orders = [{**q, "initial": inventory_order(q["initial"])} for q in orders]
        interface = self.instructions
        return {q["id"]: messages(interface["common_instructions"], q["initial"], interface["tools"]) for q in orders}

    @cached_property
    def _interactive_work_orders(self):
        # Retrieval uses the original work order, without executor-only next-action reminders.
        openings = self.public_cases()
        return {openings[q["id"]][1]["content"]: self.selection.first_user(q)["content"] for q in self.selection.tests}

    def retrieval_query(self, messages):
        content = messages[1]["content"]
        if self.family == "boolean":
            return boolean_inputs.retrieval_text(self.prefix, json.loads(content))
        if self.protocol == "interactive":
            return self._interactive_work_orders.get(content, content)
        return content

    def pyramid_query(self, case):
        """Describe the public decision for the native keyword retriever."""
        if self.family == "multi_select":
            return selection_query(self.prefix, case)
        if self.family == "dependency":
            fields = ("target", "required_output", "starting_stock", "resources", "remaining_calls",
                      "installed", "required", "pinned", "objective", "available_releases")
            return json.dumps({key: case[key] for key in fields if key in case}, ensure_ascii=False)
        if self.prefix == "P":
            question = case["question"]
            board, button = question["before"], question["action"]
            layout = read(self.history_path.parents[1] / "layout.json")
            tiles = {tile["button"]: tile for tile in layout["tiles"]}
            clicked = board[layout["state_order"].index(button)]
            return "Predict the next board. " + puzzle_text(board, button, tiles) + f" Clicked cell value: {clicked}."
        before, action = case["before"], case["action"]
        if self.prefix == "TK":
            from tank_env.public import comparison
            return (f"Predict the levels after opening valve {action}. Starting levels: {before}. "
                    f"Comparison: {comparison(before, action)}.")
        if self.prefix == "Q":
            from queue_editor_env.public import branch
            color = self.instructions["inspection_colors"][action]
            return (f"Predict the queue after pressing {action}. Inspect color {color}. "
                    f"Position case: {branch(before, action, self.instance)}. Current queue: {' '.join(before)}.")
        pair = self.instructions["inspection_pairs"][action]
        return f"Predict the tracks after pressing {action}. Inspect station pair {pair}. Current tracks: {', '.join(before)}."

    @cached_property
    def _selection_observations(self):
        # Keep the native retrieval inputs separate from the prose shown to the executor.
        from multi_select.scenarios import selection_task
        env = self.selection
        if self.protocol == "interactive":
            return {env.first_user(q)["content"]: env.initial_observation(q) for q in env.tests}
        cases = [env.question(q) for q in env.tests]
        return {selection_task(case): case for case in cases}

    @cached_property
    def pyramid_context(self):
        return self.merge_context()

    def creation_inputs(self, messages):
        if self.family == "boolean":
            observation = self._boolean_observations_by_message[messages[1]["content"]]
            return boolean_inputs.boolean_creation_inputs(self.prefix, observation, self.pyramid_context)
        observation = self.retrieval_query(messages)
        if self.family == "multi_select":
            from multi_select import skill_case
            case = skill_case(self.instance, self.protocol, self._selection_observations[observation])
            observation = json.dumps(case, ensure_ascii=False, separators=(",", ":"))
        else:
            case = json.loads(observation)
        return {"query": self.pyramid_query(case),
                "initial_observation": observation, "context": self.pyramid_context,
                "action_space": json.dumps(case["tools"]) if "tools" in case else ""}

    def skill_messages(self, case, neutral, skill):
        if self.family == "boolean":
            return bool_protocol.messages(self.prefix, self._boolean_observations[case], "skill", skill)
        if self.protocol == "interactive":
            env = self.selection
            return env.case_opening(env.test_case(case), "skill", skill, show_step_rewards=False)
        if self.protocol == "selection":
            from multi_select import messages
            return messages(self.instance, case, "skill", skill=skill)
        if self.prefix == "P":
            from state_prediction_env.puzzle_prompts import messages_with_reference
            return messages_with_reference(self.history_path.parents[2], case, "skill", skill)
        if self.prefix == "W":
            from workflow_dependency_env.english import skill_text
            skill = skill_text(skill)
        payload = json.loads(self.retrieval_query(neutral))
        return chat(neutral[0]["content"], with_reference(payload, "skill", skill))


class DependencyRefinementInputs(FamilyInputs):
    """Grouped Ledger and Floor Plan use their public histories and the shared work-order seed."""

    def success(self, row):
        result_field = {"R": "terminal", "FP": "outcome"}[self.prefix]
        return row[result_field]["task_success"]

    def seed(self):
        from workflow_dependency_env.adapter import SuiteAdapter
        return SuiteAdapter(WORKSHOP).seed()


class StateRefinementInputs(FamilyInputs):
    """Public evidence and frozen seed used by the four-environment state launcher."""

    @staticmethod
    def success(row):
        return bool(row["terminal_reward"] if "terminal_reward" in row else row["reward"])

    def seed(self):
        return (f"---\nname: {self.instance.lower()}-next-state\n"
                "description: Predict the complete state after one action.\n---\n\n"
                "## Transition rules\n\nInfer how the requested action changes the pre-action state. "
                "Compare the recorded before and after states within each applicable case. Cite supporting "
                "observations and identify unresolved effects. A failed attempt can contain valid transitions.\n")
