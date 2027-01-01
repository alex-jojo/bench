"""Exercise the comparison interface with native environments and offline generations."""
import json
import sys
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from experiments.baseline_eval import case_skills, evaluate, main
from experiments.baseline_suites import CONTROLS, METHODS, Suite


class SharedEvaluation(unittest.TestCase):
    def tokenizer_fixture(self):
        tokenizer = SimpleNamespace(apply_chat_template=lambda *a, **kw: [10, 11],
                                    convert_tokens_to_ids=lambda _: 3, encode=lambda *a, **kw: [4])
        return SimpleNamespace(AutoTokenizer=SimpleNamespace(from_pretrained=lambda *a, **kw: tokenizer))

    def test_single_chat_and_replay_across_all_environments(self):
        import httpx
        from experiments.baseline_replay import replay

        families = {"boolean": ("MX", "OD", "CO", "HT"), "state_prediction": ("P", "TK", "Q", "R"),
                    "multi_select": ("GB", "PR", "MR", "OL"), "dependency": ("W", "R", "CU", "FP")}
        for family, prefixes in families.items():
            for prefix in prefixes:
                suite = Suite(family, prefix + "01")
                qid = next(iter(suite.questions))
                sent = []
                terminal = {"GB": "seal", "MR": "ready", "OL": "submit"}
                answer = "{}"
                if prefix in terminal:
                    answer = json.dumps({"tool": terminal[prefix], "arguments": {}}, separators=(",", ":"))

                def http_send(client, request, **kwargs):
                    self.assertEqual(request.url.path, "/v1/chat/completions")
                    payload = json.loads(request.content)
                    sent.append(payload)
                    self.assertTrue(payload["chat_template_kwargs"]["enable_thinking"])
                    self.assertNotIn("structured_outputs", payload)
                    self.assertNotIn("response_format", payload)
                    self.assertEqual(payload["max_tokens"], 8192)
                    self.assertEqual(payload["temperature"], 0.0)
                    self.assertNotIn("Private reasoning", str(payload["messages"]))
                    message = {"role": "assistant", "content": answer}
                    if len(sent) % 2:
                        message["content"] = "<think>Private reasoning</think>" + answer
                    else:
                        message["reasoning_content"] = "Private reasoning"
                    choice = {"index": 0, "message": message, "finish_reason": "stop"}
                    return httpx.Response(200, request=request, json={"model": "fixture", "choices": [choice]})

                with self.subTest(family=family, prefix=prefix), tempfile.TemporaryDirectory() as tmp, patch.object(
                        httpx.Client, "send", http_send):
                    out = Path(tmp) / "run"
                    contexts = {qid: ""}
                    metrics = evaluate(suite, "given_rules", contexts, out, model="fixture",
                                       base_url="http://fixture.invalid/v1", cases=[qid],
                                       isolate_vllm_cache=True)
                    self.assertEqual(metrics["settings"]["test_tokens"], 8192)
                    self.assertEqual(metrics["recorded_test_requests"], len(sent))
                    self.assertEqual(metrics["answer_protocol"], "single-chat-thinking-v1")
                    if family == "dependency":
                        self.assertEqual(metrics["observation_protocol"], "dependency-hidden-v1")
                        self.assertGreater(len(sent), 1)
                        for payload in sent[1:]:
                            observation = json.loads(payload["messages"][-1]["content"])
                            self.assertNotIn("process_score", observation)
                            self.assertIn("observation", observation)
                            self.assertIn("format_error", observation)
                    else:
                        self.assertNotIn("observation_protocol", metrics)
                    self.assertEqual(len(sent), metrics["test_model_calls"])
                    self.assertEqual(metrics["physical_api_requests"], len(sent))
                    self.assertEqual(metrics["logical_model_calls"], metrics["test_model_calls"])
                    self.assertEqual(metrics["automatic_retries"], 0)
                    self.assertEqual(len({request["cache_salt"] for request in sent}), len(sent))
                    self.assertEqual(metrics["total"], 1)
                    expected_errors = 0 if prefix in terminal else metrics["test_model_calls"]
                    self.assertEqual(metrics["format_errors"], expected_errors)
                    if prefix == "GB":
                        from gift_box_env.dataset import OBSERVED_BOX_PROMPT
                        self.assertEqual(metrics["turn_prompt"], OBSERVED_BOX_PROMPT)
                        episode = json.loads((out / "cases" / qid / "episode.json").read_bytes())
                        first = out / "cases" / qid / "turn-01/request.json"
                        self.assertEqual(episode["initial_messages"], json.loads(first.read_bytes())["messages"])
                    if prefix == "MR":
                        # Immediate confirmation leaves both required devices off.
                        self.assertEqual(metrics["correct"], 0)
                        self.assertEqual(metrics["mean_process_rate"], 0.0)
                        self.assertEqual(metrics["cases"][0]["grade"]["max_process_points"], 2)
                        self.assertEqual(metrics["turn_prompt"], "mr_enable_only_v2")
                    self.assertEqual(replay(suite, "given_rules", contexts, out), metrics)
                    if prefix == "TK":
                        # An archived single-answer run kept the native rejection but counted zero.
                        from skill_experiments.model import save
                        episode_path = out / "cases" / qid / "episode.json"
                        episode = json.loads(episode_path.read_bytes())
                        del metrics["format_errors_version"]
                        metrics["cases"][0]["format_errors"] = episode["result"]["format_errors"] = 0
                        metrics["format_errors"] = 0
                        save(episode_path, episode)
                        save(out / "metrics.json", metrics)
                        self.assertEqual(replay(suite, "given_rules", contexts, out), metrics)
                        metrics["format_errors"] = 1
                        save(out / "metrics.json", metrics)
                        with self.assertRaises(AssertionError):
                            replay(suite, "given_rules", contexts, out)

    def test_selection_scores_the_first_response_even_if_thinking_is_incomplete(self):
        import httpx
        from experiments.baseline_replay import replay

        suite = Suite("multi_select", "GB01", protocol="selection")
        replies = iter([("<think>work</think>" + '{"selected":["a","b"]}', "stop"),
                        ("<think>unfinished", "length")])
        def chat(client, request, **kwargs):
            self.assertEqual(request.url.path, "/v1/chat/completions")
            content, finish = next(replies)
            choice = {"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": finish}
            return httpx.Response(200, request=request, json={"model": "fixture", "choices": [choice]})

        with tempfile.TemporaryDirectory() as tmp, patch.object(httpx.Client, "send", chat):
            out = Path(tmp) / "run"
            cases = {"Q01": "", "Q02": ""}
            metrics = evaluate(suite, "direct", cases, out, model="fixture",
                               base_url="http://fixture.invalid/v1", cases=list(cases))
            self.assertEqual((metrics["correct"], metrics["format_errors"]), (1, 1))
            self.assertEqual((metrics["physical_api_requests"], metrics["automatic_retries"]), (2, 0))
            self.assertEqual(replay(suite, "direct", cases, out), metrics)

    def test_all_interactive_4b_methods_use_the_same_public_actions_and_replay(self):
        from experiments.baseline_replay import replay
        from experiments.legal_actions import CATALOGS, PROTOCOL, compact, constraint_for

        for prefix in ("GB", "MR", "OL", "PR"):
            suite = Suite("multi_select", prefix + "01")
            qid = next(iter(suite.questions))
            if prefix == "PR":
                app = suite.questions[qid]["initial"]["application"]["application_id"]
                constraint = constraint_for(prefix, app)
                terminal = compact(dict(tool="submit_report", arguments=dict(
                    application_id=app, report=dict(checks=[], decision="approve"))))
            else:
                tool, field, catalog, end = CATALOGS[prefix]
                terminal = compact(dict(tool=end, arguments={}))
                # Keep all public IDs, including incorrect ones, for every method.
                constraint = {"choice": [compact(dict(tool=tool, arguments={field: key})) for key in catalog] + [terminal]}

            def respond(**kwargs):
                extra = kwargs["extra_body"]
                if "structured_outputs" in extra:
                    self.assertEqual(extra["structured_outputs"], constraint)
                    choice = dict(text=terminal, finish_reason="stop")
                else:
                    self.assertTrue(extra["return_token_ids"])
                    choice = dict(text="thinking", token_ids=[7, 3], finish_reason="stop")
                raw = dict(model=kwargs["model"], choices=[choice], usage=dict(prompt_tokens=len(kwargs["prompt"])))
                return SimpleNamespace(model_dump=lambda: raw)

            for method in METHODS:
                with self.subTest(prefix=prefix, method=method), tempfile.TemporaryDirectory() as tmp, \
                        patch.dict(sys.modules, {"transformers": self.tokenizer_fixture()}), \
                        patch("skill_experiments.skillrefiner.verified_refinement", return_value={}), \
                        patch.object(suite, "refinement_adapter", return_value=None), patch("openai.OpenAI") as api:
                    client = api.return_value.__enter__.return_value
                    client.completions.create.side_effect = respond
                    out = Path(tmp) / "evaluation"
                    skills = {qid: "" if method in CONTROLS else "Frozen skill"}
                    metrics = evaluate(suite, method, skills, out, cases=[qid], refinement_dir=Path(tmp),
                                       model="Qwen3-4B", tokenizer=tmp, base_url="http://fixture.invalid/v1")
                    client.chat.completions.create.assert_not_called()
                    self.assertEqual(metrics["answer_protocol"], PROTOCOL)
                    self.assertEqual(metrics["settings"]["temperature"], 0)
                    self.assertEqual(metrics["physical_api_requests"], 2 * metrics["logical_model_calls"])
                    self.assertEqual(metrics["cache_isolation"], "vllm_per_request")
                    if prefix == "OL":
                        self.assertEqual(metrics["turn_prompt"], "ol-v1-add-section-v1")
                    self.assertEqual(replay(suite, method, skills, out), metrics)

    def test_missing_tokenizer_never_falls_back_to_chat(self):
        suite = Suite("multi_select", "GB01")
        with tempfile.TemporaryDirectory() as tmp, patch.object(Path, "is_file", return_value=False), \
                patch("openai.OpenAI") as api, self.assertRaisesRegex(ValueError, "--tokenizer"):
            evaluate(suite, "direct", {"Q01": ""}, Path(tmp) / "out", cases=["Q01"],
                     model="Qwen3-4B", base_url="http://fixture.invalid/v1")
        api.assert_not_called()

    def test_ol_id_profile_legal_actions_and_replay(self):
        from experiments.baseline_replay import replay
        from experiments.legal_actions import PROTOCOL, constraint_for

        choices = constraint_for("OL")["choice"]
        self.assertEqual(len(set(choices)), 9)
        for method, flags in (("direct", []), ("given_rules", ["--ol-v1-id-only", "--legal-actions", "--isolate-vllm-cache"])):
            with self.subTest(method=method), tempfile.TemporaryDirectory() as tmp:
                actions = iter([choices[0], choices[-1]])

                def respond(**kwargs):
                    extra = kwargs["extra_body"]
                    if "structured_outputs" in extra:
                        self.assertEqual(extra["structured_outputs"]["choice"], choices)
                        choice = dict(text=next(actions), finish_reason="stop")
                    else:
                        choice = dict(text="", token_ids=[3], finish_reason="stop")
                    raw = dict(model=kwargs["model"], choices=[choice], usage=dict(prompt_tokens=len(kwargs["prompt"])))
                    return SimpleNamespace(model_dump=lambda: raw)

                out = Path(tmp) / "evaluation"
                with patch.dict(sys.modules, {"transformers": self.tokenizer_fixture()}), patch("openai.OpenAI") as api:
                    client = api.return_value.__enter__.return_value
                    client.completions.create.side_effect = respond
                    rc = main(["multi_select", "OL01", method, "--case", "Q01", "--out", str(out),
                               "--model", "Qwen3-4B", "--base-url", "http://fixture.invalid/v1",
                               "--tokenizer", tmp, *flags])
                self.assertEqual(rc, 0)
                suite = Suite("multi_select", "OL01")
                metrics = replay(suite, method, {"Q01": ""}, out)
                self.assertEqual(metrics["answer_protocol"], PROTOCOL)
                self.assertEqual(metrics["physical_api_requests"], 4)
                self.assertEqual(metrics["settings"]["temperature"], 0)
                self.assertEqual(metrics["turn_prompt"], "ol-v1-add-section-v1")
                episode = json.loads((out / "cases/Q01/episode.json").read_bytes())
                self.assertEqual(suite.interactive.rules() in episode["initial_messages"][1]["content"],
                                 method == "given_rules")

    def test_replay_preserves_archived_two_stage_answer(self):
        from experiments.baseline_eval import run_case
        from experiments.baseline_replay import replay
        from experiments.constrained_actions import JSON_PROTOCOL
        from skill_experiments.model import Settings, save

        suite = Suite("state_prediction", "TK01")
        case = next(iter(suite.questions))
        def archived(client, settings, messages, budget, seed, turn):
            request = {"messages": messages, "metadata": {"turn_budget": budget}, "protocol": JSON_PROTOCOL,
                       "settings": {"seed": seed, "model": settings.model, "max_tokens": budget - 3}}
            save(turn / "reasoning-request.json", {**request, "input_tokens": 10})
            save(turn / "reasoning-response.json", {"model": settings.model})
            save(turn / "request.json", {**request, "input_tokens": 13})
            raw = {"model": settings.model, "choices": [{"text": "{}", "finish_reason": "stop"}]}
            save(turn / "response.json", raw)
            return "{}", True, "stop", raw

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            row = run_case(suite, case, "direct", "", out / "cases" / case, Settings(model="fixture"), None,
                           generate=archived)
            metrics = {"model": "fixture", "settings": {"test_tokens": 8192}, "cases": [row], "total": 1,
                       "case_ids": [case], "missing_cases": [], "correct": 0, "answer_protocol": JSON_PROTOCOL,
                       "format_errors_version": "native_submission_v1", "format_errors": row["format_errors"]}
            save(out / "metrics.json", metrics)
            self.assertEqual(replay(suite, "direct", {case: ""}, out), metrics)

    def test_replay_preserves_archived_interactive_prompts_and_protocols(self):
        from experiments.baseline_eval import run_interactive_case
        from experiments.baseline_replay import replay
        from skill_experiments.model import Settings, save

        for instance, method, tool, protocol in (("MR01", "direct", "ready", None),
                                                  ("GB01", "given_rules", "seal", "gb-choice-v1")):
            with self.subTest(instance=instance), tempfile.TemporaryDirectory() as tmp:
                suite = Suite("multi_select", instance)
                qid = next(iter(suite.questions))
                out = Path(tmp)
                suite.interactive.base = out / "native"

                def generate(messages, budget, metadata):
                    self.assertEqual(metadata.get("action_protocol"), protocol)
                    self.assertNotIn("Observed box now:", messages[-1]["content"])
                    turn = int(metadata["phase"].rsplit("/", 1)[1])
                    folder = out / "calls" / str(turn)
                    save(folder / "request.json", {"messages": messages, "metadata": metadata,
                         "settings": {"seed": metadata["paired_seed"], "model": "fixture"}})
                    final = "{}" if turn == 0 else json.dumps({"tool": tool, "arguments": {}})
                    text = final if protocol else "reason</think>" + final
                    save(folder / "response.json", {"choices": [{"text": text, "finish_reason": "stop"}]})
                    return SimpleNamespace(final=final, closed=True, finish="stop")

                runner = SimpleNamespace(settings=Settings(test_tokens=8192), generate=generate)
                folder = out / "cases" / qid
                row = run_interactive_case(suite, qid, method, "", folder, runner, "hidden",
                                           action_protocol=protocol, turn_prompt=None)
                self.assertEqual(row["format_errors"], 1)
                # The unversioned counter treated a complete but invalid tool call as usable.
                row["format_errors"] = 0
                episode = json.loads((folder / "episode.json").read_bytes())
                episode["result"] = row
                save(folder / "episode.json", episode)
                save(out / "metrics.json", {"cases": [row], "case_ids": [qid], "model": "fixture", "settings": {},
                                            "correct": int(row["success"]), "total": 1, "format_errors": 0,
                                            "missing_cases": [], "feedback": "hidden"})
                self.assertEqual(replay(suite, method, {qid: ""}, out)["total"], 1)

    def test_single_chat_honors_context_window(self):
        import httpx

        suite = Suite("boolean", "MX01")
        case = next(iter(suite.questions))
        def respond(client, request, **kwargs):
            payload = json.loads(request.content)
            self.assertEqual(payload["max_tokens"], 30)
            choice = {"index": 0, "message": {"role": "assistant", "content": "{}", "reasoning": "fixture"},
                      "finish_reason": "stop"}
            return httpx.Response(200, request=request, json={"model": "fixture", "choices": [choice]})
        with tempfile.TemporaryDirectory() as tmp, patch.dict(sys.modules, {"transformers": self.tokenizer_fixture()}), patch.object(
                httpx.Client, "send", respond):
            out = Path(tmp) / "run"
            metrics = evaluate(suite, "direct", {case: ""}, out, model="fixture", base_url="http://fixture.invalid",
                               cases=[case], test_tokens=64, context_window=32, tokenizer="fixture")
            self.assertEqual(metrics["settings"]["test_tokens"], 64)
            self.assertEqual(metrics["physical_api_requests"], 1)
            from experiments.baseline_replay import replay
            self.assertEqual(replay(suite, "direct", {case: ""}, out), metrics)
            full = evaluate(suite, "direct", {case: ""}, Path(tmp) / "full", model="fixture",
                            base_url="http://fixture.invalid", cases=[case], test_tokens=64,
                            context_window=2, tokenizer="fixture")
            self.assertEqual((full["status"], full["physical_api_requests"]), ("partial", 0))

    def test_skillrefiner_reconstructs_ledger_and_floor_plan_training_inputs(self):
        from skill_experiments.family_inputs import WORKSHOP
        from skill_experiments.skillrefiner import inputs
        from skill_experiments.skillrefiner_summary import PROMPTS_FILE, from_single_baseline
        from workflow_dependency_env.adapter import SuiteAdapter

        seed = SuiteAdapter(WORKSHOP).seed().encode()
        with tempfile.TemporaryDirectory() as tmp:
            for prefix, result_field in (("R", "terminal"), ("FP", "outcome")):
                for number in range(1, 13):
                    iid = f"{prefix}{number:02}"
                    with self.subTest(instance=iid):
                        suite = Suite("dependency", iid)
                        data = inputs(suite.refinement_adapter(Path(tmp)), iid)
                        public = suite.inputs
                        rows = {f"{iid}/{row['id']}": row for row in public.training(iid)}
                        self.assertEqual(data["seed_skill.md"], seed)
                        self.assertEqual(data["public_rules.txt"].decode(), public.public_rules(iid))
                        self.assertEqual(json.loads(data["binary_rewards.json"]),
                                         {key: row[result_field]["task_success"] for key, row in rows.items()})
                        traces = [json.loads(line) for line in data["traces.jsonl"].splitlines()]
                        self.assertEqual({t["trace_id"]: json.loads(t["spans"][0]["output_text"]) for t in traces}, rows)
                        self.assertEqual(json.loads(data[PROMPTS_FILE]), {
                            key: from_single_baseline(public.induction_messages(iid, row["id"]))
                            for key, row in rows.items()})

    def test_skillrefiner_checks_the_bundle_before_opening_a_client(self):
        from skill_experiments.model import save
        from skill_experiments.skillrefiner import PROTOCOL, REVISION, digest, prepare
        from skill_experiments.skillrefiner_format import REJECTION_EFFECT
        from skill_experiments.skillrefiner_summary import PROFILE

        suite = Suite("state_prediction", "P01")
        qid = next(iter(suite.questions))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "bundle"
            raw = b"Offline provenance fixture"
            evidence = prepare(suite.adapter, suite.instance, folder)
            run = dict(instance=suite.instance, revision=REVISION, protocol=PROTOCOL,
                       input_sha256=evidence, summary_prompt=PROFILE)
            counts = {key: dict(valid=1, rejected=0, repaired=0) for key in REJECTION_EFFECT}
            receipt = dict(run, sha256=digest(raw), source="offline_mock", format_counts=counts,
                           format_status="complete")
            save(folder / "SKILL.md", raw)
            save(folder / "JSON_FORMAT.json", {"counts": counts})
            save(folder / "official/combined/proposed_skill.md", raw)
            save(folder / "FROZEN.json", receipt)
            save(folder / "run.json", run)

            def score(**options):
                return evaluate(suite, "skillrefiner", {qid: raw.decode()}, Path(tmp) / "eval",
                                refinement_dir=folder, model="fixture", base_url="http://fixture.invalid",
                                cases=[qid], **options)

            with patch("openai.OpenAI", side_effect=RuntimeError("client constructed")) as client:
                with self.assertRaisesRegex(ValueError, "live evaluation"):
                    score()
                with self.assertRaisesRegex(RuntimeError, "client constructed"):
                    score(require_actual=False)
                staged = Path(tmp) / "skillrefiner"
                staged.mkdir()
                folder.rename(staged / "frozen")
                folder = staged / "frozen"
                with self.assertRaisesRegex(RuntimeError, "client constructed"):
                    evaluate(suite, "skillrefiner", {qid: raw.decode()}, staged / "test" / qid, cases=[qid],
                             model="fixture", base_url="http://fixture.invalid", require_actual=False)
                client.reset_mock()
                for file, changed in (("run.json", dict(run, revision="wrong")),
                                      ("FROZEN.json", dict(receipt, protocol="legacy")),
                                      ("inputs/traces.jsonl", b"wrong training data"),
                                      ("JSON_FORMAT.json", {"counts": {}}),
                                      ("official/combined/proposed_skill.md", b"different skill")):
                    with self.subTest(file=file):
                        path = folder / file
                        original = path.read_bytes()
                        save(path, changed)
                        with self.assertRaises(ValueError):
                            score(require_actual=False)
                        client.assert_not_called()
                        save(path, original)

    def test_retries_and_failed_evaluation_keep_physical_attempts(self):
        import httpx
        from urllib.error import HTTPError
        from experiments.four_systems.experiment import Model
        from evaluation.request_ledger import request_counts

        suite = Suite("boolean", "MX01")
        case = next(iter(suite.questions))
        with tempfile.TemporaryDirectory() as tmp, patch.dict(sys.modules, {"transformers": self.tokenizer_fixture()}), patch(
                "evaluation.request_ledger.time.sleep"), patch.object(httpx.Client, "send", autospec=True) as send:
            send.side_effect = lambda client, req, **kw: httpx.Response(503, request=req, json={"error": "offline"})
            path = Path(tmp) / "run"
            from openai import InternalServerError
            with self.assertRaises(InternalServerError):
                evaluate(suite, "direct", {case: ""}, path, model="fixture", base_url="http://fixture.invalid", cases=[case])
            failed, = Path(tmp).glob("run.failed-*")
            self.assertFalse(path.exists())
            self.assertEqual(send.call_count, 3)
            self.assertEqual(request_counts(failed), {"logical_model_calls": 1, "physical_api_requests": 3, "automatic_retries": 2})

            model = Model("GB01", path, numbered_calls=True)
            response = {"model": model.settings.model, "usage": {"prompt_tokens": 2},
                        "choices": [{"text": "reason</think>seal", "finish_reason": "stop"}]}
            with patch.object(model, "post", side_effect=[HTTPError("url", 503, "busy", {}, None), response]):
                model.generate([], 100, {"phase": "test"})
            self.assertEqual(request_counts(path), {"logical_model_calls": 1, "physical_api_requests": 2, "automatic_retries": 1})

    def test_floor_plan_cli_isolates_each_vllm_request(self):
        import httpx

        requests = []

        def chat(client, request, **kwargs):
            payload = json.loads(request.content)
            requests.append(payload)
            self.assertEqual(payload["max_tokens"], 8192)
            action = "resolve_door_positions" if len(payload["messages"]) == 2 else "publish"
            final = json.dumps({"action": {"name": action, "arguments": {"work_order_id": "floor-plan-02"}}})
            return httpx.Response(200, request=request, json={"model": payload["model"], "choices": [{
                "index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "</think>" + final},
            }]})

        with tempfile.TemporaryDirectory() as temp, patch.object(httpx.Client, "send", chat):
            root = Path(temp)
            args = ["dependency", "FP01", "given_rules", "--case", "T02", "--model", "fixture",
                    "--base-url", "http://fixture.invalid/v1"]
            self.assertEqual(main([*args, "--out", str(root / "shared")]), 0)
            self.assertEqual(main([*args, "--out", str(root / "isolated"), "--isolate-vllm-cache"]), 0)

            metrics = json.loads((root / "isolated" / "metrics.json").read_bytes())
            self.assertEqual(metrics["settings"]["temperature"], 0.0)
            self.assertEqual(metrics["correct"], 1)
            self.assertEqual(metrics["cache_isolation"], "vllm_per_request")
            self.assertEqual(len(requests), 4)
            salts = []
            for turn, (shared, isolated) in enumerate(zip(requests[:2], requests[2:]), 1):
                expected = root / "isolated" / "cases" / "T02" / f"turn-{turn:02}" / "request.json"
                saved_salt = json.loads(expected.read_bytes())["extra_body"]["cache_salt"]
                self.assertEqual(isolated.pop("cache_salt"), saved_salt)
                self.assertEqual(isolated, shared)
                self.assertEqual(shared["temperature"], 0.0)
                salts.append(saved_salt)
            self.assertEqual(len(set(salts)), 2)

    def test_families_and_conditions(self):
        groups = {"boolean": ("MX01", "OD01", "CO01", "HT01"),
                  "multi_select": ("GB01", "PR01", "MR01", "OL01"),
                  "state_prediction": ("P01", "TK01", "Q01", "R01"),
                  "dependency": ("W12", "CU01", "R01", "FP02")}
        for family, instances in groups.items():
            for iid in instances:
                with self.subTest(family=family, instance=iid):
                    suite = Suite(family, iid)
                    case = next(iter(suite.questions))
                    self.assertEqual(len(suite.questions), 12)
                    openings = {}
                    for method in METHODS:
                        skill = "" if method in CONTROLS else "Frozen fixture"
                        openings[method] = suite.opening(case, method, skill, suite.session(case))
                    self.assertEqual(openings["direct"][0], openings["skillopt"][0])
                    self.assertTrue(all(openings[m] == openings["skillopt"] for m in METHODS if m not in CONTROLS))
                    self.assertNotIn("Frozen fixture", str(openings["direct20"]))
                    self.assertIn("Frozen fixture", openings["skillopt"][1]["content"])
                    self.assertNotEqual(openings["direct20"], openings["direct"])
                    self.assertNotEqual(openings["given_rules"], openings["direct"])
                    with tempfile.TemporaryDirectory() as root, patch(
                            "experiments.baseline_eval.chat_turn", return_value=("{}", True, "stop", {"model":"fixture"})):
                        out = Path(root) / "eval"
                        metrics = evaluate(suite, "skillopt", {case: "Frozen fixture"}, out,
                                           model="fixture", base_url="http://fixture.invalid/v1", cases=[case])
                        saved = json.loads((out / "cases" / case / "episode.json").read_bytes())
                        self.assertEqual(saved["initial_messages"], openings["skillopt"])
                        self.assertEqual(metrics["total"], 1)
                        self.assertGreater(metrics["test_model_calls"], 0)
                        self.assertEqual(metrics["format_errors_version"], "native_submission_v1")
                        self.assertEqual(metrics["format_errors"], metrics["test_model_calls"])
                        self.assertEqual(saved["result"]["format_errors"], metrics["format_errors"])
                        self.assertEqual(metrics["correct"], 0)

    def test_format_errors_distinguish_invalid_payloads_from_wrong_answers(self):
        from experiments.baseline_eval import run_case, run_interactive_case
        from skill_experiments.model import Settings

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for family, iid, protocol, final in (
                    ("state_prediction", "TK01", None, '{"next_state":[0,0,0,0]}'),
                    ("multi_select", "PR01", "selection", '{"selected":[]}')):
                suite = Suite(family, iid, protocol=protocol)
                qid = next(iter(suite.questions))
                for reply, usable, expected in ((final, True, 0), ("{}", True, 1), (final, False, 1)):
                    def generate(*args):
                        return reply, usable, "stop" if usable else "length", {"model": "fixture"}
                    row = run_case(suite, qid, "direct", "", root / iid, Settings(), None, generate=generate)
                    self.assertFalse(row["success"])
                    self.assertEqual(row["format_errors"], expected)

            suite = Suite("multi_select", "PR01")
            qid = next(iter(suite.questions))
            app_id = suite.questions[qid]["initial"]["application"]["application_id"]
            for index, (report, expected) in enumerate((({}, 1), ({"checks": [], "decision": "approve"}, 0))):
                suite.interactive.base = root / str(index)
                reply = json.dumps({"tool": "submit_report", "arguments": {"application_id": app_id, "report": report}})
                runner = SimpleNamespace(settings=Settings(), generate=lambda *args:
                                         SimpleNamespace(final=reply, closed=True, finish="stop"))
                row = run_interactive_case(suite, qid, "direct", "", root / str(index) / "case", runner, "hidden")
                self.assertFalse(row["success"])
                self.assertEqual(row["format_errors"], expected)

    def test_dependency_hidden_scores_and_legacy_replay(self):
        import httpx
        from experiments.baseline_eval import solver_protocol
        from experiments.baseline_replay import replay
        from skill_experiments.model import save

        suite = Suite("dependency", "W01")
        qid = "T01"
        contexts = {qid: ""}
        actions = iter(("form_core", "calibrate_bench", "finish_work_order"))
        sent = []

        def chat(client, request, **kwargs):
            messages = json.loads(request.content)["messages"]
            sent.append(messages)
            order = json.loads(messages[1]["content"])
            action = {"name": next(actions), "arguments": {"work_order_id": order["work_order_id"]}}
            message = {"role": "assistant", "content": "<think></think>" + json.dumps({"action": action})}
            choice = {"index": 0, "message": message, "finish_reason": "stop"}
            return httpx.Response(200, request=request, json={"model": "fixture", "choices": [choice]})

        with tempfile.TemporaryDirectory() as tmp, patch.object(httpx.Client, "send", chat):
            out = Path(tmp) / "run"
            metrics = evaluate(suite, "direct", contexts, out, model="fixture",
                               base_url="http://fixture.invalid/v1", cases=[qid])
            folder = out / "cases" / qid
            episode = json.loads((folder / "episode.json").read_bytes())
            receipts = [s["observation"] for s in episode["steps"]]
            self.assertEqual([r["process_score"] for r in receipts], [0.0, 0.5, 1.0])
            self.assertEqual(metrics["mean_necessary_output_process_score"], 1.0)
            self.assertEqual(metrics["correct"], 1)
            self.assertEqual(len(sent), 3)
            for index, messages in enumerate(sent):
                self.assertNotIn("process_score", str(messages))
                for receipt, msg in zip(receipts[:index], messages[3::2], strict=True):
                    self.assertEqual(json.loads(msg["content"]),
                                     {k: v for k, v in receipt.items() if k != "process_score"})
            self.assertEqual(replay(suite, "direct", contexts, out), metrics)

            # Reconstruct the requests made before dependency observations were versioned.
            for number in (2, 3):
                path = folder / f"turn-{number:02}" / "request.json"
                request = json.loads(path.read_bytes())
                for receipt, msg in zip(receipts, request["messages"][3::2]):
                    msg["content"] = json.dumps(receipt, ensure_ascii=False, separators=(",", ":"))
                save(path, request)
            with self.assertRaises(AssertionError):
                replay(suite, "direct", contexts, out)
            self.assertEqual(metrics.pop("observation_protocol"),
                             solver_protocol(suite, "fixture")["observation_protocol"])
            save(out / "metrics.json", metrics)
            self.assertEqual(replay(suite, "direct", contexts, out), metrics)
            save(out / "metrics.json", {**metrics, "observation_protocol": "unknown"})
            with self.assertRaisesRegex(ValueError, "observation_protocol"):
                replay(suite, "direct", contexts, out)

    def test_dependency_tool_contract_and_premature_submission(self):
        from experiments.baseline_eval import run_case
        from skill_experiments.model import Settings

        with tempfile.TemporaryDirectory() as tmp:
            for iid in ("W01", "R01", "CU01", "FP01"):
                suite = Suite("dependency", iid)
                qid = next(iter(suite.questions))
                order = json.loads(suite.opening(qid, "direct", "", suite.session(qid))[1]["content"])
                args = {"work_order_id": order["work_order_id"]}
                actions = iter((("missing_tool", args), ("inspect", {}), (order["submission_tool"], args)))
                def generate(client, settings, messages, *unused):
                    self.assertIn("process_score", messages[1]["content"])
                    for message in messages[3::2]:
                        self.assertNotIn("process_score", json.loads(message["content"]))
                    name, arguments = next(actions)
                    return json.dumps({"action": {"name": name, "arguments": arguments}}), True, "stop", {"model": "fixture"}
                with self.subTest(iid=iid):
                    row = run_case(suite, qid, "direct20", "", Path(tmp) / iid, Settings(), None, generate=generate)
                    self.assertFalse(row["success"])
                    self.assertEqual((row["model_calls"], row["format_errors"]), (3, 2))

    def test_pipeline_replays_shared_results(self):
        import httpx
        from experiments.legal_actions import PROTOCOL, compact
        from skill_experiments.model import Settings
        from skill_experiments.pipeline import Pipeline
        from skillopt_bench.benchmarks import DATA, load_adapter

        def chat(client, request, **kwargs):
            payload = json.loads(request.content)
            if env == "pr":
                self.assertEqual(request.url.path, "/v1/completions")
                if "structured_outputs" in payload:
                    action = dict(tool="submit_report", arguments=dict(application_id=next(applications),
                                  report=dict(checks=[], decision="approve")))
                    choice = dict(text=compact(action))
                else:
                    self.assertTrue(payload["return_token_ids"])
                    choice = dict(text="", token_ids=[3])
                return httpx.Response(200, request=request, json={
                    "model": payload["model"], "choices": [dict(choice, index=0, finish_reason="stop")],
                    "usage": {"prompt_tokens": len(payload["prompt"])}})
            if not getattr(chat, "context_limit_sent", False):
                chat.context_limit_sent = True
                return httpx.Response(400, request=request, json={"error": {
                    "code": "context_length_exceeded", "message": "Too many input tokens"}})
            self.assertEqual(request.url.path, "/v1/chat/completions")
            message = {"role": "assistant", "content": '{"label":"P0"}', "reasoning_content": "fixture"}
            choice = {"index": 0, "message": message, "finish_reason": "stop"}
            return httpx.Response(200, request=request, json={"model": payload["model"], "choices": [choice]})
        for env, iid in (("mail", "MX01"), ("pr", "PR01")):
            with self.subTest(env=env), tempfile.TemporaryDirectory() as temp, \
                    patch.object(httpx.Client, "send", chat), patch.dict(sys.modules, {"transformers": self.tokenizer_fixture()}):
                out = Path(temp) / "run"
                adapter = load_adapter(env, DATA[env])
                if env == "pr":
                    applications = (q["initial"]["application"]["application_id"] for q in adapter.questions(iid))
                pipeline = Pipeline(adapter, out, Settings(), lambda messages: 10, None,
                                    instances=[iid], conditions=["direct"], shared_test={
                                        "base_url": "http://fixture.invalid/v1", "tokenizer": temp if env == "pr" else None})
                metrics = pipeline.run()[iid]["direct"]
                if env == "pr":
                    self.assertEqual(metrics["answer_protocol"], PROTOCOL)
                    self.assertTrue((out / "provenance/environment_code/legal_actions.py").is_file())
                expected = 11 if env == "mail" else 12
                self.assertEqual(metrics["total"], expected)
                aggregate = json.loads((out / "AGGREGATE.json").read_bytes())["direct"]
                self.assertEqual(aggregate["tested"], expected)
                self.assertEqual(aggregate["skipped_tests"], 12 - expected)
                audit = json.loads((out / "AUDIT.json").read_bytes())
                self.assertEqual(audit["shared_evaluation_turns_replayed"], metrics["test_model_calls"])

    def test_transient_windows_publish_lock_preserves_finished_output(self):
        from skill_experiments.model import publish

        rename = Path.rename
        locked = PermissionError("directory in use")
        locked.winerror = 5
        calls = []

        def publish_after_unlock(path, destination):
            calls.append(path)
            if len(calls) == 1:
                raise locked
            return rename(path, destination)

        with tempfile.TemporaryDirectory() as temp, patch.object(Path, "rename", publish_after_unlock), patch("time.sleep"):
            out = Path(temp) / "eval"
            with publish(out) as stage:
                (stage / "metrics.json").write_bytes(b"{}")
            self.assertEqual((out / "metrics.json").read_bytes(), b"{}")
            self.assertEqual(calls, [stage, stage])
            with self.assertRaises(OSError):
                with publish(out) as other:
                    (other / "metrics.json").write_bytes(b"overwritten")
            self.assertEqual((out / "metrics.json").read_bytes(), b"{}")

    def test_training_seeds_are_frozen_without_scoring(self):
        from skill_experiments.model import Settings
        from skill_experiments.pipeline import Pipeline
        from skill_experiments.pipeline_test_support import response
        from skillopt_bench.benchmarks import DATA, load_adapter

        def extract(payload, metadata):
            self.assertEqual(metadata["endpoint"], "extraction")
            return response("A reusable mail rule.", payload["max_tokens"])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            pipeline = Pipeline(load_adapter("mail", DATA["mail"]), out, Settings(), lambda _: 17, extract,
                                conditions=["qwen_twenty"], instances=["MX01"], shared_test={})
            result = pipeline.run()["MX01"]["qwen_twenty"]
            self.assertEqual(result, {"status": "extracted", "planned": 0})
            folder = out / "conditions/qwen_twenty/instances/MX01"
            self.assertEqual(len(list((folder / "individual_skills").glob("*.md"))), 20)
            self.assertFalse((folder / "evaluation").exists())
            self.assertEqual(json.loads((out / "AUDIT.json").read_bytes())["cases_replayed"], 0)
            with self.assertRaisesRegex(ValueError, "Unknown held-out comparison method"):
                evaluate(None, "qwen_twenty", {}, out, model="fixture", base_url="unused")

    def test_selection_and_missing_case_skill(self):
        suite = Suite("multi_select", "PR01", protocol="selection")
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "Q01").mkdir()
            (root / "Q01/TASK_SKILL.md").write_text("Q01 skill", encoding="utf8")
            cases = ["Q01", "Q02"]
            skills = case_skills("bge_top5", cases, case_dir=root)
            with patch("experiments.baseline_eval.chat_turn", return_value=(
                    '{"selected":[]}', True, "stop", {"model":"fixture"})):
                result = evaluate(suite, "bge_top5", skills, root / "out", model="fixture",
                                  base_url="http://fixture.invalid/v1", cases=cases)
            self.assertEqual(result["missing_cases"], ["Q02"])
            self.assertEqual((result["status"], result["total"], result["planned"]), ("partial", 1, 2))
