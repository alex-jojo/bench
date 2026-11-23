"""Inspect and extract skills from the four balanced Boolean benchmarks."""
import argparse
import json
from pathlib import Path

from . import bool_protocol
from .adapters import MailAdapter
from .model import save

ROOT = Path(__file__).resolve().parents[1]
MAIL_PROFILE = ROOT / "email_classification_env/prompts/mail_mixed_english_v4_trace2skill"
METHODS = ("qwen_one", "qwen_twenty", "trace2skill")


class RoutingHotelEvidence:
    record_mode = "combined"
    skill_schema = bool_protocol.SKILL_SCHEMA

    def __init__(self, environment):
        from code_review_routing_pilot import episode
        from hotel_booking_env import ROOT as hotel_root
        self.environment = environment
        folder = episode.DATA.parent if environment == "CO" else hotel_root
        self.profile = json.loads((folder / "skill_profile.json").read_bytes())
        self.structure = episode.PUBLIC_STRUCTURE if environment == "CO" else ""

    def instances(self):
        from code_review_routing_pilot.episode import FULL_REPOSITORIES
        from hotel_booking_env import COMPANIES
        return FULL_REPOSITORIES if self.environment == "CO" else COMPANIES

    def training(self, instance):
        if instance not in self.instances():
            raise ValueError("Unknown Boolean instance.")
        if self.environment == "CO":
            from code_review_routing_pilot import episode
            folder = episode.DATA.with_name("data12_balanced") / instance / "public"
            records = episode.read_rows(folder / "training20.jsonl")
            public = episode.read_rows(folder / "test12.jsonl")[0]
        else:
            from hotel_booking_env import ROOT as hotel_root, questions
            records = json.loads((hotel_root / "historical_references.json").read_bytes())[instance]["history"]
            public = questions(instance)[0]
        rows = [bool_protocol.skill_trajectory(self.environment, row, task=public["task"], options=public["options"])
                for row in records]
        if ([r["id"] for r in rows] != [f"H{i:02}" for i in range(1, 21)]
                or sum(self.success(r) for r in rows) != 10):
            raise ValueError("Expected twenty distinct ordered demonstrations with balanced feedback.")
        return rows

    @staticmethod
    def training_id(row):
        return row["id"]

    success = staticmethod(bool_protocol.skill_outcome)

    def seed(self):
        return self.profile["initial_SKILL.md"]

    def evolution_system(self, stage):
        return (self.profile[stage + "_system.txt"] + "\n\n" + self.structure).rstrip()

    def analysis_messages(self, row):
        outcome = "success" if self.success(row) else "error"
        body = self.profile[outcome + "_analysis_user.txt"].replace("{agent_log}", json.dumps(row, ensure_ascii=False))
        return [{"role": "system", "content": self.evolution_system(outcome + "_analysis")},
                {"role": "user", "content": bool_protocol.SKILL_SOURCE + "\n" + body}]

    def induction_messages(self, instance, trace_id=None):
        from order_checkout_env.run_skill20 import SINGLE_SCOPE
        rows = self.training(instance)
        if trace_id is not None:
            rows = [r for r in rows if r["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown training record.")
        scope = SINGLE_SCOPE if trace_id else (MAIL_PROFILE / "qwen_all20_scope.txt").read_text(encoding="utf-8")
        if self.environment == "CO":
            task = ("Learn a reusable CODEOWNERS review-routing skill from the supplied training evidence for one "
                    "repository. A correct submission confirms that team for the recorded path. An incorrect submission "
                    "excludes only that team. Use the observed path, the submitted team and the explicit feedback. "
                    "Separate established observations from inferred conditions. Write one concise actionable Markdown "
                    "skill in English for future paths in this repository.")
        else:
            task = ("Learn a reusable hotel selection skill from the supplied training evidence for one company. "
                    "Correct feedback confirms the hotel for that trip. Incorrect feedback excludes only the submitted "
                    "hotel for that trip. Write a concise actionable Markdown skill in English for future trips. "
                    "Distinguish observations from inferred travel policy.")
        return [{"role": "system", "content": (task + "\n" + scope + "\n\n" + self.structure).rstrip()},
                {"role": "user", "content": bool_protocol.SKILL_SOURCE + "\n" +
                 "\n".join(json.dumps(r, ensure_ascii=False) for r in rows)}]


def evidence(instance):
    family = instance[:2]
    if family == "MX":
        adapter = MailAdapter(ROOT / "storage/balanced_mail_order_en_v1/mail")
    elif family == "OD":
        from order_checkout_env.run_trace2skill import CheckoutEvidence, PROFILE, TRACES
        adapter = CheckoutEvidence(PROFILE, TRACES)
    elif family in ("CO", "HT"):
        adapter = RoutingHotelEvidence(family)
    else:
        raise ValueError("Select an MX, OD, CO or HT instance.")
    if instance not in adapter.instances():
        raise ValueError("Unknown Boolean instance.")
    return adapter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("trajectories")
    prompts = commands.add_parser("messages")
    prompts.add_argument("--method", choices=METHODS, required=True)
    prompts.add_argument("--trace")
    run = commands.add_parser("extract")
    run.add_argument("--method", choices=METHODS, required=True)
    run.add_argument("--config", type=Path, required=True, help="Benchmark config with an extraction endpoint")
    run.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    adapter = evidence(args.instance)
    rows = adapter.training(args.instance)
    if args.command == "trajectories":
        for row in rows:
            print(json.dumps(row, ensure_ascii=False))
        return
    if args.command == "messages":
        by_id = {r["id"]: r for r in rows}
        if args.method == "qwen_one" and args.trace:
            parser.error("Pooled induction uses all twenty trajectories.")
        if args.method != "qwen_one" and args.trace not in by_id:
            parser.error("Select one historical ID with --trace, for example H01.")
        msgs = (adapter.analysis_messages(by_id[args.trace]) if args.method == "trace2skill"
                else adapter.induction_messages(args.instance, args.trace))
        print(json.dumps(msgs, ensure_ascii=False, indent=2))
        return

    from dataclasses import asdict
    from .__main__ import load_config, token_counter
    from .model import HttpTransport, Settings
    from .pipeline import Pipeline
    from .trace2skill import UpstreamTrace2Skill
    config = load_config(args.config)
    settings = Settings(**config["settings"])
    transport = HttpTransport(config["endpoints"], settings)
    cap = settings.extraction_cap((args.method,))
    health = transport.check(["extraction"], {"extraction": cap})
    if health["extraction"]["model"] != settings.model:
        raise ValueError("Extraction endpoint serves a different model.")
    extractor = UpstreamTrace2Skill(config["upstream"]) if args.method == "trace2skill" else None
    if extractor is not None:
        extractor.check()
    pipeline = Pipeline(adapter, args.out, settings, token_counter(config["tokenizer"]), transport,
                        conditions=[args.method], instances=[args.instance], actual=True,
                        endpoints=config["endpoints"], trace_extractor=extractor)
    args.out.mkdir(parents=True, exist_ok=False)
    save(args.out / "manifest.json", {"instance": args.instance, "method": args.method, "settings": asdict(settings),
                                      "skill_schema": bool_protocol.SKILL_SCHEMA, "source": "actual_model_api"})
    save(args.out / "training.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    pipeline.extract(args.instance, args.method, args.out)


if __name__ == "__main__":
    main()
