"""Test-set discovery and isolated work orders for the report refresh suite."""

import json
from graphlib import TopologicalSorter
from pathlib import Path

from .core import ROOT, Episode, design_mechanism, public_initial, read_json


RULE_FORMATS = ("workshop", "lineage", "table", "prose")


def get_suite(mode):
    if mode == "grouped":
        from .grouped import GroupedSuite
        return GroupedSuite()
    if mode == "build":
        from .build import BuildSuite
        return BuildSuite()
    if mode == "refresh":
        return SuiteAdapter()
    raise ValueError(f"Unknown report mode: {mode}")


def rule_reference(policy, rules_format="workshop"):
    if rules_format in ("workshop", "lineage"):
        reference = {
            "scope": "General rules for the current instance, not a per-question plan.",
            "processing_prerequisites_AND": policy["parents"],
            "product_acceptance_AND": policy["targets"],
            "local_output_acceptance": "An explicitly named local worksheet must be current.",
            "planning": "Reuse current worksheets and supplied refreshes. Refresh only stale worksheets "
                        "needed for the stated goal, including a stale target worksheet itself. Any "
                        "independent legal order is allowed. Submit using the specified final tool."
        }
        if rules_format == "lineage":
            parents = policy["parents"]
            sources_for = {source: {source} for source in policy["sources"]}
            for sheet in TopologicalSorter(parents).static_order():
                if sheet in parents:
                    sources_for[sheet] = set().union(*(sources_for[p] for p in parents[sheet]))
            reference["worksheets_invalidated_by_source"] = {
                source: sorted(sheet for sheet in parents if source in sources_for[sheet])
                for source in policy["sources"]
            }
            reference["revision_accounting"] = [
                "Initially STALE is the union of the table entries for all corrected_sources. Every sheet outside that union is current.",
                "Remove each sheet named in supplied_refreshes from STALE. Each subsequent successful refresh removes exactly its named sheet.",
                "Read the required worksheet names from product_acceptance_AND or the local target. If a required sheet is in STALE, refresh its stale ancestors first, then that sheet. An input outside STALE can already be used.",
                "Publish once every required worksheet is outside STALE."
            ]
        return json.dumps(reference, separators=(",", ":"))
    lines = ["Worksheet dependencies for this reporting policy. Each worksheet reads all and only "
             "the direct inputs listed. A correction makes every dependent result stale, including "
             "indirect dependents. Independent results remain current.",
             "Source ledgers and feeds: " + ", ".join(sorted(policy["sources"])) + "."]
    dependencies = sorted(policy["parents"].items())
    if rules_format == "table":
        lines.extend(["", "| Upstream inputs (all required) | Direction | Downstream worksheet |",
                      "| --- | :---: | --- |"])
        for sheet, parents in dependencies:
            lines.append(f"| {' AND '.join(parents)} | → | {sheet} |")
        lines.append("")
    elif rules_format == "prose":
        for sheet, parents in dependencies:
            lines.append(f"The {sheet} worksheet reads " + " and ".join(parents) + ".")
    else:
        raise ValueError(f"Unknown dependency format: {rules_format}")
    lines.append("Publication requires all worksheets listed for the requested pack to be current.")
    for target, sheets in sorted(policy["targets"].items()):
        lines.append(f"The {target} requires " + " and ".join(sheets) + ".")
    return "\n".join(lines)


class SuiteAdapter:
    name = "report_refresh"

    def __init__(self, data=None):
        self.data = ROOT / "data" if data is None else Path(data)

    def instances(self):
        return [entry["instance"] for entry in read_json(self.data / "public/INDEX.json")]

    def order_set(self, instance):
        return next(entry["order_set"] for entry in read_json(self.data / "public/INDEX.json")
                    if entry["instance"] == instance)

    def reference(self, instance, rules_format):
        return rule_reference(read_json(self.data / "private" / instance / "MECHANISM.json"), rules_format)

    def artifacts(self):
        inputs = [ROOT / n for n in ("core.py", "adapter.py", "fixtures.py", "run_direct.py", "mechanisms.json")]
        for group in ("public", "evaluation", "private"):
            inputs.extend(sorted((self.data / group).rglob("*.json")))
        return inputs

    def questions(self, instance):
        if instance not in self.instances():
            raise ValueError(f"No released orders for {instance}")
        return read_json(self.data / "evaluation" / instance / "QUESTIONS_12.json")

    def session(self, instance, question):
        if instance not in self.instances():
            raise ValueError(f"No released orders for {instance}")
        private = self.data / "private" / instance
        mechanism = read_json(private / "MECHANISM.json")
        if mechanism != design_mechanism(instance):
            raise ValueError("Dataset mechanism differs from the versioned design")
        for task in read_json(private / "TEST_TASKS.json"):
            if task["id"] == question["id"]:
                if question.get("initial") != public_initial(task):
                    raise ValueError("Question differs from the frozen initial state")
                return Episode(mechanism, task)
        raise ValueError(f"Unknown test order: {question['id']}")
