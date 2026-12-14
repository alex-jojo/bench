"""Public training evidence for the native skill methods."""
from experiments.four_systems.experiment import METHODS, NAMES, block, compact
from skill_experiments.history_rewards import reward_guide


class PolicyInputs:
    record_mode = "combined"
    allow_grouped_success_reports = True

    def __init__(self, env):
        self.env = env
        self.training = env.training
        self.training_id = env.training_id
        self.success = env.success

    def instances(self):
        return [self.env.inst]

    def public_rules(self, instance):
        return self.env.skill_context

    def induction_messages(self, instance, trace_id=None):
        if instance != self.env.inst:
            raise ValueError(f"Expected {self.env.inst}")
        return self.env.induction(trace_id)

    def analysis_messages(self, row):
        name = "success" if self.success(row) else "error"
        schema = (METHODS / "prompts" / (name + "_memory_schema.txt")).read_text()
        if self.env.inst.startswith(("MR", "OL")):
            from multi_select.chat_history import recorded_messages
            return [block("system", self.env.skill_context + "\n\nAnalyze the recorded attempt. "
                          "Cite its trajectory ID and the observed steps. Follow this memory schema.\n\n" + schema),
                    *recorded_messages([row])]
        return [
            block("system", "Analyze the recorded attempt under the following task protocol. "
                  "Support each claim with the trajectory ID and observed steps. "
                  "Preserve unresolved conditions. Return the analysis in the specified memory format.\n\n"
                  + self.env.system + "\n\n" + reward_guide(self.env.inst) + "\n\n" + schema),
            block("user", "Recorded attempt\n" + compact(self.env.history(row))),
        ]

    def seed(self):
        title = NAMES[self.env.inst]
        return (f"---\nname: {self.env.inst.lower()}-policy\ndescription: Complete {title.lower()} "
                f"tasks using the instance policy.\n---\n# {title}\n\n## Applicability rules\n\n"
                "Use the instance's recorded evidence.\n\n## Procedure\n\nRead the current task, "
                "apply the policy, and use the available tools to finish.\n")

    def evolution_system(self, stage):
        template = (METHODS / "prompts" / (stage + "_system.txt")).read_text()
        common = template.split("\n\n", 3)[3]
        common = common.replace("for gift packing at a single store. Refine the item inclusion rules and packing procedure",
                                "for this task. Refine the applicability rules and tool procedure")
        common = common.replace("for a shelf item, then test it against the cited order profiles and sealed boxes",
                                "for one candidate, then test it against the cited profiles and outcomes")
        common = common.replace("inclusion rules and packing calls", "applicability rules and tool calls")
        return ("Learn a reusable policy for " + NAMES[self.env.inst].lower()
                + ". Cite observed evidence for every proposed change.\n\n" + common)
