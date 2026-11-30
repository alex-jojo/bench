"""Offline English-prompt acceptance checks. Run from the bench checkout."""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
import traceback


ROOT = Path.cwd().resolve()
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT))
HAN = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]")
UNICODE_ESCAPE = re.compile(r"\\u([0-9a-fA-F]{4})")


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines() if line.strip()]


class Audit:
    def __init__(self):
        self.counts = Counter()
        self.examples = []
        self.violations = 0
        self.details = {}

    def text(self, category, location, value):
        self.counts[category] += 1
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
        if "\\u" in text:
            text = UNICODE_ESCAPE.sub(lambda match: chr(int(match[1], 16)), text)
        match = HAN.search(text)
        if match:
            self.violations += 1
            if len(self.examples) < 16:
                i = match.start()
                self.examples.append({"stage":category, "at":location, "excerpt":text[max(0,i-48):i+86]})

    def messages(self, stage, location, messages):
        assert isinstance(messages,list) and [item["role"] for item in messages] == ["system","user"], location
        for msg in messages:
            assert isinstance(msg["content"],str) and msg["content"].strip(), location
        self.text(stage,location,messages)


def check_ids(items, wanted):
    assert len(items) == wanted and len({item["id"] for item in items}) == wanted


def audit_adapter(audit, adapter, expected_instances, select=None):
    instances = adapter.instances()
    assert list(instances) == expected_instances, instances
    audit.details["instances"] = list(instances)
    audit.details["data"] = str(adapter.data)
    seed = adapter.seed()
    audit.text("initial_skill","seed",seed)
    for iid in instances:
        train = adapter.training(iid)
        check_ids(train,20)
        queries = adapter.questions(iid)
        check_ids(queries,12)
        session_for,rules = select(iid) if select else (adapter.session, adapter.complete_rules(iid))
        exp = adapter.experiences(iid)
        audit.messages("induction_all20",iid,adapter.induction_messages(iid))
        for row in train:
            rid = adapter.training_id(row)
            name = f"{iid}/{rid}"
            audit.text("training",name,row)
            audit.messages("induction_one",name,adapter.induction_messages(iid,rid))
            audit.messages("trace_analysis",name,adapter.analysis_messages(row))
        for q in queries:
            name = f"{iid}/{q['id']}"
            audit.text("public_question",name,q)
            session = session_for(iid,q)
            for condition,kind,ctx in (("direct","none",""),("given_rules","rules",rules),
                                       ("direct20","experiences",exp),("skill_input","skill",seed)):
                audit.messages(condition,name,session.messages(kind,ctx))


def configured(audit, env, args):
    from skill_experiments.adapters import create_adapter
    from skill_experiments.__main__ import load_config
    name,prefix,size = {"mail":("mail_mixed","MX",12),"puzzle":("puzzle","P",12),
                        "pr":("pr01_af_twelve.example","PR",12)}[env]
    cfg = load_config(ROOT / "experiments/skill_experiments/configs" / (name+".json"))
    data = Path(cfg["data"])
    adapter = create_adapter(cfg["environment"],data,cfg.get("prompt_dir"))
    audit_adapter(audit,adapter,[f"{prefix}{n:02}" for n in range(1,size+1)])
    if env == "mail":
        from email_classification_env.catalog import ONE_STEP_TOOLS, TOOLS
        from email_classification_env.session import OneStepEmailEnvironment
        from offline_skill_pyramid.mail import PREPARED, mail_groups
        from skill_experiments.qwen_merge20 import merge_input, PROMPT
        from skill_experiments.bge_top5 import public_text
        audit.text("tools","one-step",ONE_STEP_TOOLS)
        audit.text("tools","batch",TOOLS)
        for iid in adapter.instances():
            for q in adapter.questions(iid):
                episode = OneStepEmailEnvironment(data,instance=iid,case=q["id"])
                name = f"{iid}/{q['id']}"
                audit.text("cli_observation",name,episode.observation())
                audit.text("bge_query",name,public_text("mail_mixed",q))
        if args.fixtures_only:
            return
        groups, hashes = mail_groups(adapter,PREPARED)
        for g in groups:
            iid = g["instance"]
            merged,sources = merge_input(PREPARED,hashes,g,PROMPT.read_text(encoding="utf-8"))
            audit.messages("merge20",iid,merged)
            for src in sources:
                f = Path(src["path"])
                assert hashlib.sha256(f.read_bytes()).hexdigest() == src["sha256"]
                audit.text("frozen_qwen20_skill",f"{iid}/{src['id']}",f.read_text(encoding="utf-8"))


def workflow(audit,args):
    from workflow_dependency_env.adapter import SuiteAdapter
    from workflow_dependency_env.instances import load_mechanism
    from workflow_dependency_env.runner import correct_rules
    frozen_root = ROOT / "tasks/dependency/workshop/editions/workshop_suite12_gpu6_20261109_v1"
    data = args.workflow_data or frozen_root / "data"
    adapter = SuiteAdapter(data)
    archived = []
    frozen = None
    def select(iid):
        nonlocal frozen
        if read(data / "private" / iid / "MECHANISM.json") == load_mechanism(iid):
            return adapter.session, correct_rules(adapter,iid)
        if not (iid == "W12" and data.resolve() == (frozen_root / "data").resolve()):
            raise ValueError(f"Unrecognized dataset/mechanism mismatch for {iid} at {data}")
        if frozen is None:
            path_copy = sys.path[:]
            try:
                spec = importlib.util.spec_from_file_location("bench_frozen_workflow_driver",frozen_root/"driver.py")
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                frozen = (mod.SuiteAdapter(data),mod.correct_rules)
            finally:
                sys.path[:] = path_copy
        old,rule = frozen
        archived.append(iid)
        return old.session,rule(old,iid)
    audit_adapter(audit,adapter,[f"W{n:02}" for n in range(1,13)],select)
    audit.details["frozen_engine_for"] = archived


def order(audit,args):
    from order_checkout_env.environment import DATA_DIR, OrderEnvironment
    canonical = Path(DATA_DIR)
    archive = ROOT / "tasks/boolean/checkout-promotions/source/data"
    suite = read(canonical / "suite.json")
    instances = [f"OD{n:02}" for n in range(1,13)]
    assert suite["instances"] == instances
    audit.details.update(instances=instances,data=str(canonical))
    has_old = archive.is_dir() and archive.resolve() != canonical.resolve()
    audit.details["legacy_compatibility_checked"] = has_old
    for iid in instances:
        public = canonical / "instances" / iid / "public"
        train = rows(public/"training20.jsonl")
        qs = rows(public/"test12.jsonl")
        assert len(train)==20
        check_ids(qs,12)
        for n,r in enumerate(train):
            audit.text("training",f"{iid}/{n+1}",r)
        for q in qs:
            name = f"{iid}/{q['id']}"
            audit.text("public_question",name,q)
            for condition in ("direct","direct20","given_rules"):
                episode = OrderEnvironment(iid,q["id"],condition)
                current = episode.messages()
                audit.messages(condition,name,current)
                if has_old:
                    old = OrderEnvironment(iid,q["id"],condition,data_dir=archive)
                    assert old.messages() == current, ("English rendering from old schema differs",name,condition)
                    audit.messages("legacy_"+condition,name,old.messages())


def audit_rows(audit, group, training, questions):
    check_ids(training, 20)
    check_ids(questions, 12)
    for category, items in (("training", training), ("public_question", questions)):
        for item in items:
            audit.text(category, f"{group}/{item['id']}", item)


def code_review(audit, args):
    from code_review_routing_pilot import episode

    audit.details["instances"] = list(episode.FULL_REPOSITORIES)
    for iid in episode.FULL_REPOSITORIES:
        root = episode.DATA.with_name("data12_mixed") / iid
        training = rows(root / "public/training20.jsonl")
        questions = rows(root / "public/test12.jsonl")
        answers = read(root / "author/answer_key.json")
        audit_rows(audit, iid, training, questions)
        audit.text("answers", iid, answers)
        for q in questions:
            case = q["id"]
            name = f"{iid}/{case}"
            for condition in episode.CONDITIONS:
                audit.messages(condition, name, episode.mixed_messages(iid, case, condition))
            for option in q["options"]:
                result = episode.score(iid, case, json.dumps({"team": option}), mixed=True)
                assert result == {"valid": True, "correct": option == answers[case]}, name


def gift_box(audit, args):
    from gift_box_env import dataset
    from gift_box_env.verify import verify_suite

    base = dataset.DEFAULT_DATA.parent
    instances = [f"GB{n:02d}" for n in range(1, 13)]
    audit.details["instances"] = instances
    verify_suite(base)
    for iid in instances:
        root = base / iid
        questions = dataset.questions(root)
        audit_rows(audit, iid, dataset.histories(root), questions)
        audit.text("answers", iid, read(root / "private/answers.json"))
        audit.messages("induction_all20", iid, dataset.induction_messages(root))
        for q in questions:
            for condition in ("direct", "direct20", "given_rules"):
                audit.messages(condition, f"{iid}/{q['id']}", dataset.execution_messages(root, q["id"], condition))


def meeting_room(audit, args):
    from meeting_room_env import core
    from meeting_room_env.verify import verify_suite

    audit.details["instances"] = list(core.INSTANCES)
    verify_suite()
    for iid in core.INSTANCES:
        root = core.data_for(iid)
        training = rows(root / "public/training/trajectories.jsonl")
        questions = core.questions(iid)
        audit_rows(audit, iid, training, questions)
        audit.text("answers", iid, read(root / "private/answers.json"))
        for record in training:
            rid = record["id"]
            audit.text("replay", f"{iid}/{rid}", rows(root / "public/training/replays" / f"{rid}.jsonl"))
        for q in questions:
            for condition in ("direct", "given_rules"):
                audit.messages(condition, f"{iid}/{q['id']}", core.messages(q, condition, iid))


def hotel_booking(audit, args):
    import hotel_booking_env as hotel

    answers = rows(hotel.ROOT / "author" / "answer_key.jsonl")
    by_case = {(row["company"], row["id"]): row["hotel_en"] for row in answers}
    assert len(answers) == len(by_case) == 144
    trip_answers = set()
    audit.details["instances"] = list(hotel.COMPANIES)
    references = read(hotel.ROOT / "historical_references.json")
    for company in hotel.COMPANIES:
        history = references[company]["history"]
        check_ids(history, 20)
        for record in history:
            audit.text("training", f"{company}/{record['id']}", record)
        questions = hotel.questions(company)
        assert [q["id"] for q in questions] == list(hotel.CASES)
        assert len({q["trip"] for q in questions}) == len(questions)
        for q in questions:
            name = f"{company}/{q['id']}"
            expected = by_case[company, q["id"]]
            assert expected in q["options"] and len(q["options"]) == len(set(q["options"])) == 4, name
            trip_answers.add((q["trip"], expected))
            audit.text("public_question", name, q)
            audit.messages("direct", name, hotel.messages(q))
            for condition in ("given_rules", "direct20"):
                audit.messages(condition, name, hotel.messages(q, company, condition))
            for option in q["options"]:
                result = hotel.score(company, q, json.dumps({"label": option}))
                assert result == {"valid": True, "task_success": option == expected}, name
    assert len({trip for trip, _ in trip_answers}) == 36
    assert len(trip_answers) == 144


def audit_component(audit, questions, training):
    assert len({q["work_order_id"] for q in questions}) == len(questions) == 12
    check_ids(training, 20)
    for question in questions:
        audit.text("public_question", question["work_order_id"], question)
    for row in training:
        audit.text("training", row["id"], row)


def component_installation(audit, args):
    from component_upgrade_env import install_dataset as dataset
    from dependency_trajectories.release import DATA, generate

    training = {}
    for instance in dataset.INSTANCES:
        _, records, _ = dataset.verify(instance)
        questions = [dataset.public_order(order) for order in dataset.ORDERS[instance]]
        audit_component(audit, questions, records)
        training[instance] = records
    assert generate("component", dataset.INSTANCES, training) == (DATA / "component.zip").read_bytes()


def export_only(audit, args):
    from tempfile import TemporaryDirectory
    from component_upgrade_single_env import dataset
    from dependency_trajectories.release import DATA

    shipped = ROOT / "tasks/dependency/export-only/source/data/fixtures_v6"
    with TemporaryDirectory() as tmp:
        generated = Path(tmp) / "fixtures"
        dataset.build(generated)
        files = {p.relative_to(shipped) for p in shipped.rglob("*") if p.is_file()}
        native = Path("native_training.zip")
        assert {p.relative_to(generated) for p in generated.rglob("*") if p.is_file()} == files | {native}
        for path in sorted(files):
            assert (generated / path).read_text(encoding="utf-8") == (shipped / path).read_text(encoding="utf-8"), path
        assert (generated / native).read_bytes() == (DATA / "export_only.zip").read_bytes()
    audit_component(audit, read(shipped / "public/questions.json"), rows(shipped / "public/training.jsonl"))


CHECKS = {"cu01": component_installation, "cu01s": export_only,
          "mail": configured, "pr": configured, "puzzle": configured,
          "workflow": workflow, "order": order, "code_review": code_review,
          "gift_box": gift_box, "meeting_room": meeting_room, "hotel_booking": hotel_booking}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--only",choices=CHECKS,nargs="+")
    p.add_argument("--workflow-data",type=Path)
    p.add_argument("--fixtures-only",action="store_true",help="Validate the shipped tasks without loading external frozen mail skills")
    args = p.parse_args()
    result = {"root":str(ROOT),"model_calls":0,"environments":{}}
    for env in args.only or CHECKS:
        audit = Audit()
        error = None
        try:
            check = CHECKS[env]
            if check is configured:
                configured(audit, env, args)
            else:
                check(audit, args)
        except Exception:
            error = traceback.format_exc()
        rec = {"passed":error is None and audit.violations == 0, "counts":dict(audit.counts),
               **audit.details,"han_violations":audit.violations,"examples":audit.examples}
        if error:
            rec["error"] = error
        result["environments"][env] = rec
        print(env, json.dumps(rec,ensure_ascii=True),flush=True)
    result["passed"] = all(row["passed"] for row in result["environments"].values())
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
