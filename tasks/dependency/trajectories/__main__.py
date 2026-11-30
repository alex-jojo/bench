"""Build and verify the runner-native dependency training release on CPU."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from floor_plan_env.inference import infer as infer_floor_plan
from .native import layout_for, public_history, read
from .release import DATA, FAMILIES, generate, question_key
from .public_plans import ledger_planner, processing_planner, release_planner
from .suites import ROOT, WORKSHOP, sources, tests
from .workshop_histories import compact_files
from .identifiability import component_closures, export_behavior, identifiable

def evaluate(family, worlds, archive):
    layout = layout_for(family)
    result = {}
    question_index = []
    fields = ("work_order_id", "target", "starting_stock", "required_output", "installed",
              "required", "pinned", "objective", "resources", "remaining_calls", "submission_tool")
    for world in worlds:
        prefix = world + "/"
        ids = sorted({name.split("/")[1] for name in archive.namelist() if name.startswith(prefix)})
        histories = [public_history(archive, family, world, ident) for ident in ids]
        for ident, (order, _) in zip(ids, histories):
            question_index.append({"archive": family + ".zip", "instance": world, "trajectory_id": ident,
                                   "question": {k: order[k] for k in fields if k in order}})
        questions = {question_key(family, order) for order, _ in histories}
        grades = [read(archive, f"{world}/{ident}/" + ("RESULT.json" if layout == "workshop" else "grade.json"))
                  for ident in ids]
        successes = sum(g.get("task_success", g.get("success")) for g in grades)
        lengths = [len(turns) for _, turns in histories]
        if len(questions) != 20 or successes != 10 or not all(4 <= n <= 8 for n in lengths):
            raise ValueError(f"Training contract failed for {world}")
        if family == "floor_plan":
            plan, rules = infer_floor_plan(histories)
        else:
            planner = {"ledger": ledger_planner, "export_only": release_planner}.get(family, processing_planner)
            plan = planner(histories)
        cases = {}
        for ident, ep, opening in tests(family, world):
            order = json.loads(opening[1]["content"])
            if question_key(family, order) in questions:
                raise ValueError(f"Training question reused in evaluation: {world}/{ident}")
            if "reference_context" in order:
                raise ValueError("Test prompt contains a hidden rule")
            moves = plan(order)
            for move in moves:
                action = move if isinstance(move, dict) else {"name": move, "arguments": {"work_order_id": order["work_order_id"]}}
                ep.step(json.dumps({"action": action}))
            grade = ep.grade() if layout in ("workshop", "ledger") else ep.grade
            if not ep.done or not grade.get("success_and_optimal", grade.get("success", False)):
                raise ValueError(f"Public plan failed on {world}/{ident}: {moves}; {grade}")
            cases[ident] = len(moves)
        if len(cases) != 12 or len(histories) != 20:
            raise ValueError(f"Incomplete verification for {world}")
        if layout == "workshop":
            rules = identifiable(histories)
        elif family == "component":
            rules = component_closures(histories)
        elif family == "export_only":
            rules = export_behavior(histories)
        elif family == "ledger":
            # ledger_planner has enumerated all evidence-consistent AND masks and
            # inventory effects, rejecting any ambiguity on reachable states.
            rules = {"reachable_transitions_verified": True}
        result[world] = {"training": len(histories), "distinct_training_questions": len(questions),
                         "training_successes": successes, "training_failures": len(histories) - successes,
                         "minimum_steps": min(lengths), "maximum_steps": max(lengths),
                         "identified_rules": rules, "successful": len(cases), "test_calls": cases}
    return result, question_index


def run(mode, directory):
    report = {}
    questions = []
    directory = directory.resolve()
    if mode == "build":
        directory.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=directory if mode == "build" else None) as tmp:
        stage = Path(tmp)
        for family, worlds in FAMILIES.items():
            name = family + ".zip"
            expected = generate(family, worlds)
            if mode == "build":
                (stage / name).write_bytes(expected)
            path = (stage if mode == "build" else directory) / name
            raw = path.read_bytes()
            if raw != expected:
                raise ValueError(f"Release differs from fresh CPU replay: {name}")
            with ZipFile(BytesIO(raw)) as archive:
                cases, index = evaluate(family, worlds, archive)
                questions.extend(index)
            report[family] = {"sha256": sha256(raw).hexdigest(), "instances": cases}
        certificate = (json.dumps(report, indent=2) + "\n").encode()
        index_bytes = "".join(json.dumps(q, separators=(",", ":")) + "\n" for q in questions).encode()
        if directory == DATA.resolve():
            files = {}
            for world in FAMILIES["workshop"]:
                rows = [row for row, _, _ in sources("workshop", world)]
                files.update(compact_files(WORKSHOP, world, rows))
            for world in FAMILIES["floor_plan"]:
                rows = [row for row, _, _ in sources("floor_plan", world)]
                path = ROOT / "tasks/dependency/floor-plan/source/data/public/instances" / world / "TRAINING20.jsonl"
                files[path] = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows).encode()
            for path, raw in files.items():
                if path.is_file() and path.read_bytes() == raw:
                    continue
                if mode == "build":
                    temp = stage / path.relative_to(ROOT)
                    temp.parent.mkdir(parents=True, exist_ok=True)
                    temp.write_bytes(raw)
                    path.parent.mkdir(parents=True, exist_ok=True)
                    temp.replace(path)
                else:
                    raise ValueError(f"Learner input differs from replay: {path}")
        if mode == "build":
            # All families must replay and solve their tests before any file is published.
            (stage / "verification.json").write_bytes(certificate)
            (stage / "training_questions.jsonl").write_bytes(index_bytes)
            for name in [*(family + ".zip" for family in FAMILIES), "training_questions.jsonl", "verification.json"]:
                (stage / name).replace(directory / name)
        elif (directory / "training_questions.jsonl").read_bytes() != index_bytes:
            raise ValueError("Training question index differs from the archived openings")
        elif (directory / "verification.json").read_bytes() != certificate:
            raise ValueError("Verification certificate differs from the measured result")
    print(json.dumps({family: sum(v["successful"] for v in entry["instances"].values())
                      for family, entry in report.items()}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("build", "verify"))
    parser.add_argument("--out", type=Path, default=DATA)
    args = parser.parse_args()
    run(args.mode, args.out)
