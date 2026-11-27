"""Native Trace2Skill evolution and frozen SkillPyramid construction and retrieval."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import time

from experiment import BENCH, DATA, METHODS, NAMES, PR, block, compact, read, save, work
from experiments.four_systems.action_protocol import tool_catalog
from experiments.gift_methods import action_generation
from gift_inputs import GiftInputs
from multi_select import skill_case
from skill_experiments.history_rewards import reward_guide
from skill_experiments.case_queries import selection_query


class PolicyInputs:
    record_mode = "combined"
    allow_grouped_success_reports = True

    def __init__(self, env):
        self.env = env
        self.training = env.training
        self.training_id = env.training_id
        self.success = env.success

    def public_rules(self, instance):
        return self.env.skill_context

    def induction_messages(self, instance, trace_id=None):
        if instance != self.env.inst:
            raise ValueError(f"Expected {self.env.inst}")
        return self.env.induction(trace_id)

    def analysis_messages(self, row):
        name = "success" if self.success(row) else "error"
        schema = (METHODS / "prompts" / (name + "_memory_schema.txt")).read_text()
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


class CreationInputs:
    def __init__(self, env):
        self.env = env

    def public_rules(self, instance):
        return self.env.skill_context

    def creation_inputs(self, question):
        if self.env.inst.startswith("GB"):
            return GiftInputs(DATA[self.env.inst].parent).creation_inputs(question)
        user = self.env.first_user(question)
        case = skill_case(self.env.inst, self.env.protocol, json.loads(user["content"]))
        return {"query":selection_query(self.env.inst[:2], case),
                "context": self.env.skill_context, "initial_observation":compact(case),
                "action_space":tool_catalog(self.env.inst)}


def next_attempt(root):
    root.mkdir(parents=True, exist_ok=True)
    number = 1
    while True:
        dest = root / f"attempt-{number:03d}"
        try:
            dest.mkdir()
            return dest
        except FileExistsError:
            number += 1


def trace(env, model, group):
    from skill_experiments.trace2skill import UpstreamTrace2Skill
    dest = group / "context.md"
    if not dest.is_file():
        if env.inst.startswith("GB"):
            adapter = GiftInputs(DATA[env.inst].parent)
        elif env.inst.startswith("PR"):
            adapter = PR
        else:
            adapter = PolicyInputs(env)
        driver = UpstreamTrace2Skill(BENCH / "Trace2Skill")
        learned = driver.extract(adapter, env.inst, next_attempt(group/"extraction"), model)
        save(dest, learned)
    skill = dest.read_text()
    workers = action_generation.WORKERS if env.inst.startswith("GB") else 4
    work(env.tests, lambda q: env.play("trace2skill", q, skill, model), workers=workers)


def wait_for_seeds(env):
    paths = {r["id"]:env.base/"induction"/(r["id"]+".md") for r in env.train}
    if len(paths) != 20:
        raise ValueError("Expected twenty distinct training trajectories")
    log = env.base.parents[1] / "logs" / (env.inst[:2] + "-qwen.log")
    while not all(p.is_file() for p in paths.values()):
        if log.is_file() and ("FINISHED "+env.inst[:2]+" qwen") in log.read_text():
            raise ValueError("Qwen seed generation ended with missing artifacts for " + env.inst)
        time.sleep(20)
    return paths


def pyramid(env, model, group):
    from build_native import build, tree_hashes
    from run_pair import PyramidModel, case_skill, verified_leaf
    receipt_file = group / "receipt.json"
    if receipt_file.is_file():
        receipt = read(receipt_file)
    else:
        source = group / "seeds"
        for rid, path in wait_for_seeds(env).items():
            body = verified_leaf(env, rid, path, compact)
            ident = env.inst.lower() + "-" + rid.lower()
            heading = next((line.strip("# ") for line in body.splitlines() if line.startswith("#")), rid)
            save(source/"L0"/ident/"SKILL.md",
                 f"---\nname: {ident}\ndescription: {json.dumps(heading)}\n---\n" + body)
        attempt = next_attempt(group/"builds")
        receipt = build(env.inst, source, attempt, PyramidModel(model, "offline_build", env.skill_context), BENCH/"skill_pyramid")
        save(receipt_file, receipt)
    attempt = Path(receipt["receipt_path"]).parent.parent
    adapter = CreationInputs(env)
    # Native skill creation temporarily patches a process-wide model factory.
    # Only evaluation is concurrent in this process.
    # The GB endpoint also handles task-skill creation in this thread.
    play_workers = action_generation.WORKERS - 1 if env.inst.startswith("GB") else 3
    with ThreadPoolExecutor(max_workers=play_workers) as players:
        futures = []
        for q in env.tests:
            dest = group/"cases"/q["id"]/"skill.md"
            skill = case_skill(attempt, adapter, q, receipt, model, dest)
            futures.append(players.submit(env.play, "skillpyramid_offline", q, skill, model))
        for f in futures:
            f.result()
    if tree_hashes(Path(receipt["pyramid_dir"])) != receipt["pyramid_files"]:
        raise ValueError("Evaluation changed the frozen SkillPyramid")


def native(env, model, mode):
    if len(env.train)!=20:
        raise ValueError("Twenty training records required")
    group = env.base / mode
    rules = env.skill_context
    marker = group / "public_rules.txt"
    if marker.is_file():
        if marker.read_text(encoding="utf-8") != rules:
            raise ValueError("Public rules changed. Use a fresh BENCH_RUN_DIR.")
    elif group.exists() and any(group.iterdir()):
        raise ValueError("Unversioned native extraction. Use a fresh BENCH_RUN_DIR.")
    else:
        save(marker, rules)
    if mode=="trace2skill": trace(env, model, group)
    elif mode=="skillpyramid_offline": pyramid(env, model, group)
    else: raise ValueError(mode)
