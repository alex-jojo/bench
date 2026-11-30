"""Public inputs for the two native gift-packing skill methods."""
import json
from pathlib import Path

from gift_box_env.dataset import compact, format_records, histories, prompt, questions
from skill_experiments.case_queries import selection_query


PROMPTS = Path(__file__).resolve().parent / "prompts"
INSTANCES = tuple(f"GB{i:02}" for i in range(1, 13))
CONTEXT = """Each store uses a fixed policy. Each of the eight items can be unconditional,
conditional on at most two Boolean order attributes, or never required. The five attributes
are birthday, member, first_order, gift_wrap and courier. A false courier value means pickup.
A correct historical sealed box gives the complete multiset for that order profile.
Even in a failed box, the first successful placement of each required item earns 1.
Extra items, duplicates, invalid calls and sealing earn 0. A live placement
confirms the item entered the box. The current order starts with an empty box and twelve
calls, including invalid calls. Each pack adds one unit. The seal call ends the episode.
The store cannot remove an item. Current observations show the box, remaining budget and
session status. Correctness is hidden during execution."""
ACTIONS = [
    {"tool": "pack", "arguments": {"item": "<one shelf ID>"}},
    {"tool": "seal", "arguments": {}},
]


class GiftInputs:
    record_mode = "combined"

    def __init__(self, data):
        self.data = Path(data)

    def instances(self):
        return INSTANCES

    def public_rules(self, instance):
        from multi_select import learning_rules
        return learning_rules(instance, "interactive", self.training(instance))

    def training(self, instance):
        return histories(self.data / instance)

    def training_id(self, row):
        return row["id"]

    def induction_messages(self, instance, trace_id=None):
        from gift_box_env.dataset import induction_messages
        return induction_messages(self.data / instance, trace_id)

    def success(self, row):
        return row["outcome"]["task_success"]

    def analysis_messages(self, row):
        schema = "success_memory_schema" if self.success(row) else "error_memory_schema"
        objective = prompt("induction").split("\n\nReturn one concise Markdown skill")[0]
        instructions = (PROMPTS / (schema + ".txt")).read_text(encoding="utf-8")
        return [
            {"role": "system", "content": "\n\n".join((objective, CONTEXT, instructions))},
            {"role": "user", "content": "Analyze this recorded attempt. Cite the episode and observed steps.\n"
                                        + format_records([row])},
        ]

    def seed(self):
        return (
            "---\nname: gift-packing\ndescription: Pack and seal an order under the current store's policy.\n"
            "---\n# Gift packing\n\n## Item inclusion rules\n\nUse the recorded evidence for this store.\n\n"
            "## Procedure\n\nRead the order, choose the required shelf items, pack them and seal the box.\n"
        )

    def evolution_system(self, stage):
        return (PROMPTS / (stage + "_system.txt")).read_text(encoding="utf-8")

    def creation_inputs(self, question):
        return {"query": selection_query("GB", question["initial"]), "context": CONTEXT,
                "initial_observation": compact(question["initial"]),
                "action_space": compact(ACTIONS)}


def preflight(data):
    from gift_box_env.dataset import execution_messages, induction_messages

    adapter = GiftInputs(data)
    stores = {}
    for instance in INSTANCES:
        root = data / instance
        training = adapter.training(instance)
        cases = questions(root)
        assert [r["id"] for r in training] == [f"R{i:02}" for i in range(1, 21)]
        assert [q["id"] for q in cases] == [f"Q{i:02}" for i in range(1, 13)]
        assert sum(adapter.success(row) for row in training) == 10
        for row in training:
            for messages in (adapter.analysis_messages(row), induction_messages(root, row["id"])):
                record = messages[1]["content"].split("<recorded_experience>\n")[1].split("\n</recorded_experience>")[0]
                assert json.loads(record) == row
        for case in cases:
            creation = adapter.creation_inputs(case)
            assert json.loads(creation["initial_observation"]) == case["initial"]
            execution = execution_messages(root, case["id"], "skill", "TEST_MARKER")
            direct = execution_messages(root, case["id"])[1]["content"]
            assert execution[1]["content"] == direct + "\n\n### Reference material (skill)\n\nTEST_MARKER"
            assert "TEST_MARKER" not in execution[0]["content"]
        stores[instance] = {"trace_analysis_inputs": len(training), "individual_skill_inputs": len(training),
                            "test_orders_per_method": len(cases)}
    return {"stores": stores, "planned_episodes": 2 * sum(s["test_orders_per_method"] for s in stores.values())}
