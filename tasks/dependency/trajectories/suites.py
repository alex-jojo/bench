"""Bind the published training recipes to their matching executable environment."""
import json
from pathlib import Path

from component_upgrade_env import install_dataset as cu
from component_upgrade_env import installation
from component_upgrade_single_env import core as single
from workflow_dependency_env.instances import load_mechanism
from .revised_w12 import recipes
from component_upgrade_single_env.fixtures import CASES as SINGLE_TESTS
from report_refresh_env import grouped_histories as ledger
from workflow_dependency_env import core as workshop
from workflow_dependency_env.history_protocol import report_history

ROOT = Path(__file__).resolve().parents[3]
WORKSHOP = ROOT / "storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data"


def load(path):
    return json.loads(path.read_bytes())


def lines(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def sources(family, world, records=None):
    if family == "workshop_revised":
        yield from recipes()
    elif family == "workshop":
        config = load(WORKSHOP / "private" / world / "MECHANISM.json")
        goals = {workshop.goal_description(k)[1]: k for k in [*config["goals"], *("local:"+n for n in workshop.NODES)]}
        records = lines(WORKSHOP / "public/instances" / world / "TRAINING20.jsonl")
        for r in records:
            initial = r["initial"]
            nodes = [n for n, label in workshop.OUTPUTS.items() if label + " is already present" in initial["starting_stock"]]
            task = workshop.make_task(world, r["id"], nodes, goals[initial["target_code"]], "training")
            if workshop.public_initial(task) != initial:
                raise ValueError(f"Opening differs from released training case {world}/{r['id']}")
            ep = workshop.Episode(config, task)
            yield report_history(r), ep, ep.messages()
    elif family == "ledger":
        suite = ledger.GroupedSuite()
        for n in range(1, 11):
            ledger.training_batch(suite, n)
        if records is None:
            records = lines(ledger.RELEASE / "public/instances" / world / "TRAINING20.jsonl")
        for n, r in enumerate(records, 1):
            initial = dict(r["initial"])
            initial.pop("listed_tool_order")
            ep = ledger.GroupedOrder(suite, world, initial, ledger.case_from_initial(initial, n))
            yield r, ep, ep.messages()
    elif family == "component":
        if records is None:
            records = cu.training(world)
        for r in records:
            initial = r["initial"]
            stock_words = initial["starting_stock"].split(".")[0].replace(",", "").split()
            components = {installation.output(name): name for name in cu.LOCKFILE}
            supplied = [components[w] for w in stock_words if w in components]
            targets = [components[out] for out in initial["required_output"].split(" AND ")]
            case = cu.order(r["id"], supplied, targets)
            if installation.public_order(case) != initial:
                raise ValueError(f"Component opening mismatch: {r['id']}")
            yield r, installation.Episode(case), installation.messages(case)
    else:
        if records is None:
            records = lines(ROOT / "tasks/dependency/export-only/source/data/fixtures_v6/public/training.jsonl")
        for r in records:
            case = r["initial"]
            yield r, single.Episode(case), single.messages(case, "direct")


def tests(family, world):
    if family in ("workshop", "workshop_revised"):
        config = load(WORKSHOP / "private" / world / "MECHANISM.json")
        if family == "workshop_revised":
            config = load_mechanism(world)
        questions = {q["id"]: q["initial"] for q in load(WORKSHOP / "evaluation" / world / "QUESTIONS_12.json")}
        for task in load(WORKSHOP / "private" / world / "TEST_TASKS.json"):
            if workshop.public_initial(task) != questions[task["id"]]:
                raise ValueError("Workshop fixture mismatch")
            ep = workshop.Episode(config, task)
            yield task["id"], ep, ep.messages()
    elif family == "ledger":
        suite = ledger.GroupedSuite()
        for q in suite.questions(world):
            ep = suite.session(world, q)
            yield q["id"], ep, ep.messages()
    elif family == "component":
        for case in cu.ORDERS[world]:
            yield case["work_order_id"], installation.Episode(case), installation.messages(case)
    else:
        for case in SINGLE_TESTS:
            yield case["work_order_id"], single.Episode(case), single.messages(case, "direct")
