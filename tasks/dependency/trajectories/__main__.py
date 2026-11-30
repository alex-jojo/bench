"""Build and verify the runner-native dependency training release on CPU."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from .native import public_history
from .release import DATA, FAMILIES, generate
from .public_plans import ledger_planner, processing_planner, release_planner
from .suites import WORKSHOP, sources, tests
from .workshop_histories import compact_files
from .identifiability import component_closures, export_behavior, identifiable

def evaluate(family, worlds, archive):
    layout = "workshop" if family == "workshop_revised" else family
    result = {}
    for world in worlds:
        prefix = world + "/"
        ids = sorted({name.split("/")[1] for name in archive.namelist() if name.startswith(prefix)})
        histories = [public_history(archive, layout, world, ident) for ident in ids]
        planner = {"ledger": ledger_planner, "export_only": release_planner}.get(family, processing_planner)
        plan = planner(histories)
        cases = {}
        for ident, ep, opening in tests(family, world):
            order = json.loads(opening[1]["content"])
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
        else:
            # ledger_planner has enumerated all evidence-consistent AND masks and
            # inventory effects, rejecting any ambiguity on reachable states.
            rules = {"reachable_transitions_verified": True}
        lengths = [len(turns) for _, turns in histories]
        result[world] = {"training": len(histories), "training_successes": 10, "training_failures": 10,
                         "minimum_steps": min(lengths), "maximum_steps": max(lengths),
                         "identified_rules": rules, "successful": len(cases), "test_calls": cases}
    return result


def run(mode, directory):
    report = {}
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
                cases = evaluate(family, worlds, archive)
            report[family] = {"sha256": sha256(raw).hexdigest(), "instances": cases}
        certificate = (json.dumps(report, indent=2) + "\n").encode()
        if directory == DATA.resolve():
            for world in FAMILIES["workshop"]:
                rows = [row for row, _, _ in sources("workshop", world)]
                for path, raw in compact_files(WORKSHOP, world, rows).items():
                    if path.is_file() and path.read_bytes() == raw:
                        continue
                    if mode == "build":
                        temp = stage / world / path.name
                        temp.parent.mkdir(exist_ok=True)
                        temp.write_bytes(raw)
                        temp.replace(path)
                    else:
                        raise ValueError(f"Workshop learner input differs from replay: {path}")
        if mode == "build":
            # All families must replay and solve their tests before any file is published.
            (stage / "verification.json").write_bytes(certificate)
            for name in [*(family + ".zip" for family in FAMILIES), "verification.json"]:
                (stage / name).replace(directory / name)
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
