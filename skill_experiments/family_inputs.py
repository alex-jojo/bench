"""Public induction evidence and held-out prompts for the non-Boolean suites."""
from functools import cached_property
import json
from pathlib import Path
import re

from .public_rules import with_public_rules
from .execution_reference import with_reference
from .adapters import jsonl
from .induction_prompts import induction_system


ROOT = Path(__file__).resolve().parents[1]
WORKSHOP = ROOT / "storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data"
FAMILIES = {
    "multi_select": ("GB", "PR", "MR", "OL"),
    "dependency": ("W", "R", "CU", "FP"),
    "state_prediction": ("P", "TK", "Q", "R"),
}


# Both the ledger and the railway use R01-R12. Route by family as well as prefix.
INDUCTION_CONTEXT = {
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
        if family == "dependency" and instance == "CU01S":
            self.prefix = "CU01S"
        elif match and match[1] in FAMILIES[family]:
            self.prefix = match[1]
        else:
            raise ValueError(f"Unknown {family} instance: {instance}")
        self.family, self.instance = family, instance
        if protocol is not None and (family != "multi_select" or protocol not in ("interactive", "selection")):
            raise ValueError("Choose interactive or selection for a multi-select family")
        self.protocol = (protocol or "interactive") if family == "multi_select" else None
        self.skill_schema = f"{family}/{self.prefix}/qwen-trajectories-v1"
        if self.protocol:
            self.skill_schema += "/" + self.protocol

    def instances(self):
        return (self.instance,)

    @staticmethod
    def training_id(row):
        return row["id"]

    @cached_property
    def history_path(self):
        iid = self.instance
        if self.family == "multi_select":
            from multi_select import instance_dir
            return instance_dir(iid) / "public/training/trajectories.jsonl"
        if self.family == "dependency":
            if self.prefix == "W":
                return WORKSHOP / "public/instances" / iid / "TRAINING20.jsonl"
            if self.prefix == "R":
                return ROOT / "report_refresh_env/data/grouped_training_v10/public/instances" / iid / "TRAINING20.jsonl"
            if self.prefix == "FP":
                return ROOT / "floor_plan_env/data/public/instances" / iid / "TRAINING20.jsonl"
            if self.prefix == "CU01S":
                return ROOT / "component_upgrade_single_env/data/fixtures_v6/public/training.jsonl"
            # The current CU runner generates deterministic public CPU replays.
            return None
        if self.prefix == "P":
            return ROOT / "data/puzzle12_short_v5" / iid / "public/training/learner_pack.json"
        package = {"TK": "tank_env", "Q": "queue_editor_env", "R": "rail_junction_env"}[self.prefix]
        return ROOT / package / "data" / iid / "public/histories.json"

    @cached_property
    def histories(self):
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
                public = self.ledger
                return {key: public[key] for key in ("common_instructions", "tools")}
            if self.prefix == "FP":
                from floor_plan_env.protocol import INSTRUCTIONS, TOOLS
                return {"common_instructions": INSTRUCTIONS, "tools": TOOLS}
            if self.prefix == "CU01S":
                from component_upgrade_single_env.core import public_interface
                return public_interface()
        if self.prefix == "TK":
            from tank_env.public import PROTOCOL
            return {"protocol": PROTOCOL}
        if self.prefix == "Q":
            from queue_editor_env.public import public_context
            return public_context(self.instance)
        if self.family == "state_prediction" and self.prefix == "R":
            from rail_junction_env.prompts import BRANCH_GUIDE, map_rules
            pairs = read(self.history_path.with_name("inspection_pairs.json"))
            return {"task": map_rules(),
                    "inspection_pairs": pairs, "branch_guide": BRANCH_GUIDE}
        raise ValueError(f"No public training interface for {self.family}/{self.instance}")

    def merge_context(self):
        if self.family == "multi_select":
            if self.protocol == "interactive":
                from experiments.four_systems.public_rules import public_rules
            else:
                from multi_select import public_rules
            return public_rules(self.instance)
        if self.prefix == "W":
            from workflow_dependency_env.core import workshop_rules
            return workshop_rules()
        if self.prefix == "P":
            from state_prediction_env.puzzle_prompts import merge_context
            return merge_context(self.history_path.parents[2])
        return json.dumps(self.instructions, ensure_ascii=False, indent=2, sort_keys=True)

    def public_rules(self, instance):
        if instance != self.instance:
            raise ValueError(f"Expected {self.family}/{self.instance}")
        return self.merge_context()

    def induction_messages(self, instance, trace_id=None):
        messages = self._induction_messages(instance, trace_id)
        return with_public_rules(messages, self.public_rules(instance))

    def _induction_messages(self, instance, trace_id):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [row for row in rows if row["id"] == trace_id]
            if not rows:
                raise ValueError(f"Unknown training trajectory: {trace_id}")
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
        return chat(induction_system(objective, single=trace_id is not None),
                    {"interface": self.instructions, "trajectories": rows})

    @cached_property
    def ledger(self):
        from report_refresh_env.grouped import public_interface
        return public_interface()

    def public_cases(self):
        cases = self._public_cases()
        if self.family == "dependency" and self.prefix in ("W", "R", "CU"):
            # The native opening supplies instructions in system and the tool catalog in the work order.
            return cases
        rules = self.public_rules(self.instance)
        return {qid: with_public_rules(messages, rules) for qid, messages in cases.items()}

    def _public_cases(self):
        iid = self.instance
        if self.protocol == "interactive":
            env = self.selection
            return {q["id"]: env.opening_messages(env.first_user(q), "direct", "", show_step_rewards=False)
                    for q in env.tests}
        if self.family == "multi_select":
            import multi_select
            rows = jsonl(multi_select.instance_dir(iid) / "public/test/questions.jsonl")
            return {q["id"]: multi_select.messages(iid, q["id"]) for q in rows}
        if self.family == "dependency":
            return self.dependency_cases()
        if self.prefix == "P":
            from state_prediction_env import puzzle_prompts
            from state_prediction_env.dataset import PuzzleDataset
            data = self.history_path.parents[2]
            return {q["id"]: puzzle_prompts.messages_for(data, q["id"]) for q in PuzzleDataset(data).questions()}
        rows = read(self.history_path.with_name("questions.json"))
        if self.prefix == "R":
            from rail_junction_env.prompts import prediction_messages
            pairs = read(self.history_path.with_name("inspection_pairs.json"))
            return {q["id"]: prediction_messages({"inspection_pairs": pairs, "before": q["before"], "action": q["action"]})
                    for q in rows}
        if self.prefix == "TK":
            from tank_env.public import PredictionSession
        else:
            from queue_editor_env.public import PredictionSession
        result = {}
        for q in rows:
            prompt = PredictionSession(q).initial()
            result[q["id"]] = chat(prompt.pop("protocol"), prompt)
        return result

    def history_messages(self, case):
        if self.protocol == "interactive":
            env = self.selection
            question = next((q for q in env.tests if q["id"] == case), None)
            if question is None:
                raise ValueError(f"Unknown case {self.instance}/{case}")
            return env.opening_messages(env.first_user(question), "direct20", "", show_step_rewards=False)
        if self.protocol == "selection":
            from multi_select import messages
            return messages(self.instance, case, "direct20")
        cases = self.public_cases()
        if case not in cases:
            raise ValueError(f"Unknown case {self.instance}/{case}")
        system, user = cases[case]
        payload = json.loads(user["content"])
        if self.family == "state_prediction" and self.prefix == "R":
            from rail_junction_env.prompts import prediction_messages
            return with_public_rules(prediction_messages({**payload, "histories": self.histories}),
                                     self.public_rules(self.instance))
        evidence = self.induction_messages(self.instance)[1]["content"]
        return chat(system["content"], with_reference(payload, "experiences", evidence))

    def dependency_cases(self):
        from report_refresh_env.protocol import messages
        iid = self.instance
        if self.prefix == "CU":
            from component_upgrade_env import install_dataset, installation
            return {q["work_order_id"]: installation.messages(q) for q in install_dataset.ORDERS[iid]}
        if self.prefix == "CU01S":
            from component_upgrade_single_env.core import messages as single_messages
            return {q["work_order_id"]: single_messages(q, "direct") for q in read(self.history_path.with_name("questions.json"))}
        if self.prefix == "W":
            from workflow_dependency_env.core import opening_messages
            return {q["id"]: opening_messages(q["initial"])
                    for q in read(WORKSHOP / "evaluation" / iid / "QUESTIONS_12.json")}
        if self.prefix == "FP":
            orders = read(ROOT / "floor_plan_env/data/evaluation" / iid / "QUESTIONS_12.json")
        else:
            orders, = [rows for pair, rows in self.ledger["orders_by_pair"].items() if iid in pair.split("-")]
        interface = self.instructions
        return {q["id"]: messages(interface["common_instructions"], q["initial"], interface["tools"]) for q in orders}

    @staticmethod
    def retrieval_query(messages):
        return messages[1]["content"]

    def creation_inputs(self, messages):
        observation = self.retrieval_query(messages)
        case = json.loads(observation)
        system = messages[0]["content"]
        task = system.partition("### Task\n")[2].strip().split("\n", 1)[0]
        return {"query": case.get("target") or case.get("instruction") or task or system.split("\n", 1)[0],
                "initial_observation": observation, "context": system,
                "action_space": json.dumps(case["tools"]) if "tools" in case else ""}

    def skill_messages(self, case, neutral, skill):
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
