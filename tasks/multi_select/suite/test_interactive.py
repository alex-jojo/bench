"""Regression tests for native held-out trajectories and online reward visibility."""
import json
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from experiments.four_systems.experiment import Env
from multi_select import histories, instance_dir
from multi_select.scenarios import with_option_guidance
from evaluation.baseline_eval import main


def call(tool, **arguments):
    return {'tool': tool, 'arguments': arguments}


def successful_actions(instance, case, target):
    if instance.startswith('GB'):
        return [call('pack', item=k) for k in target] + [call('seal')]
    if instance.startswith('MR'):
        return [call('enable_device', device=k) for k in sorted(target)] + [call('ready')]
    if instance.startswith('OL'):
        return [call('add_section', section=k) for k in target] + [call('submit')]
    application = case['initial']['application']['application_id']
    return [call('inspect', application_id=application, check_id=row['check_id']) for row in target['checks']] + [
        call('submit_report', application_id=application, report=target)]


class ScriptedModel:
    settings = SimpleNamespace(model='offline_replay', test_tokens=8192, temperature=0.0)

    def __init__(self, replies):
        self.replies = iter(replies)
        self.observations = []
        self.turns = []
        self.first_messages = None

    def generate(self, messages, budget, metadata):
        if self.first_messages is not None:
            assert messages[0] == self.first_messages[0]
        if self.first_messages is None:
            self.first_messages = messages[:2]
        content = messages[-1]['content']
        self.turns.append(content)
        if len(messages) > 2:
            self.observations.append(json.loads(content.split('\n\n', 1)[0].split('\n', 1)[1]))
        output = next(self.replies)
        return SimpleNamespace(closed=output is not None, finish='length' if output is None else 'stop',
                               final=output or '')


def scripted_chat(generate):
    def chat(client, settings, messages, budget, seed, folder, **kwargs):
        output = generate(messages, budget, {})
        return output.final, output.closed, output.finish, {"model": settings.model}
    return chat


class InteractiveTests(unittest.TestCase):
    def test_mr_training_matches_live_requests_and_post_episode_scores(self):
        from meeting_room_env.core import INSTANCES
        from meeting_room_env.recover import booking_from_order, recover_messages
        from multi_select.structured_history import CHAT_FILE, structured_record
        from skill_experiments.family_inputs import FamilyInputs
        from algorithm.skill_state import public_events, training_text

        for instance in INSTANCES:
            inputs = FamilyInputs("multi_select", instance, protocol="interactive")
            env = inputs.selection
            pooled = inputs.induction_messages(instance)
            direct = inputs.public_cases()["Q04"]
            demo = inputs.history_messages("Q04")
            self.assertEqual(demo[0], direct[0])
            self.assertEqual(len(pooled), 2)
            self.assertEqual(len(demo), 2)
            current, evidence = demo[1]["content"].split("\n\n### Reference material (experiences)\n\n")
            self.assertEqual(current, direct[1]["content"])
            self.assertEqual(evidence, pooled[1]["content"])
            self.assertEqual(list(map(json.loads, evidence.splitlines())), env.train)
            chats = list(map(json.loads, inputs.history_path.with_name(CHAT_FILE).read_bytes().splitlines()))
            for record, chat in zip(env.train, chats, strict=True):
                rid = record["id"]
                with self.subTest(instance=instance, case=rid):
                    # The archived system predates the shared option-name guidance.
                    system, *turns = chat["messages"]
                    history = [{**system, "content": with_option_guidance(system["content"])}, *turns]
                    self.assertEqual(record, structured_record(instance, chat))
                    booking = booking_from_order(history[1]["content"])
                    case = dict(id=rid, booking=booking, initial_on=[])
                    live = env.case_opening(case, "direct", "", show_step_rewards=False)
                    room, _ = env.start(case)
                    self.assertEqual(history[:2], live)
                    self.assertNotIn("Complete operating policy", str(history))
                    self.assertNotIn('"booking":', str(history))
                    self.assertTrue(4 <= len(record["steps"]) <= 8)
                    for step in record["steps"]:
                        text = json.dumps(step["action"], separators=(",", ":"))
                        event, content, done = env.step(room, text, True)
                        self.assertNotIn("reward", event)
                        live.append(dict(role="assistant", content=text))
                        if not done:
                            live.append(dict(role="user", content=content))
                    self.assertEqual(history, live)
                    self.assertEqual(room.status, "ready")
                    single = inputs.induction_messages(instance, rid)
                    self.assertEqual(len(single), 2)
                    self.assertEqual(json.loads(single[1]["content"]), record)
                    self.assertEqual(record["outcome"]["task_success"], chat["task_success"])
                    self.assertIn(record["initial"]["request"], history[1]["content"])
                    text = training_text(inputs, instance, rid)
                    self.assertEqual(json.loads(text), record)
                    events = public_events(text)
                    for n, step in enumerate(record["steps"], 1):
                        self.assertEqual(events[f"step/{n}"], step)
            self.assertEqual(len(recover_messages(env.train)), 8)
            self.assertEqual(recover_messages(env.train), recover_messages(chats))

    def test_mr_openings_match_standalone_benchmark(self):
        from evaluation.baseline_suites import Suite
        from meeting_room_env.core import INSTANCES
        from meeting_room_env.prompts import opening

        for protocol in ("interactive", "selection"):
            for instance in INSTANCES:
                suite = Suite("multi_select", instance, protocol=protocol)
                for case in suite.questions:
                    for method in ("direct", "given_rules", "direct20", "skill"):
                        with self.subTest(protocol=protocol, instance=instance, case=case, method=method):
                            skill = "Example" if method == "skill" else None
                            expected = opening(instance, case, method, protocol=protocol, skill=skill)
                            self.assertEqual(suite.opening(case, method, skill or "", None), expected)

    def test_mr_v2_rejects_legacy_actions_and_resets_between_bookings(self):
        from meeting_room_env.core import INSTANCES, VERSION
        from skill_experiments.family_inputs import FamilyInputs

        for instance in INSTANCES:
            env = Env(instance)
            self.assertIn(VERSION, FamilyInputs("multi_select", instance).skill_schema)
            with self.assertRaisesRegex(ValueError, "MR v2"):
                env.start({**env.tests[0], "initial_on": ["a"]})
            answers = json.loads((instance_dir(instance) / "private/answers.json").read_bytes())
            for case in env.tests:
                with self.subTest(instance=instance, case=case["id"]):
                    session, opening = env.start(case)
                    self.assertEqual(session.on, set())
                    self.assertIn("All devices are off", opening["content"])
                    for bad in (call("set_device", device="x", on=True),
                                call("enable_device", device="x", on=False),
                                call("enable_device", device="unknown"),
                                call("ready", device="a")):
                        event, _, done = env.step(session, json.dumps(bad), True)
                        self.assertFalse(event["ok"] or done)
                        self.assertEqual(event["on"], [])
                    target = answers[case["id"]]
                    for device in reversed(target):
                        action = call("enable_device", device=device)
                        event, _, done = env.step(session, json.dumps(action), True)
                        self.assertTrue(event["ok"])
                        self.assertFalse(done)
                        self.assertNotIn("reward", event)
                    self.assertFalse(env.grade(session, case)["task_success"])
                    _, _, done = env.step(session, json.dumps(call("ready")), True)
                    self.assertTrue(done and env.grade(session, case)["task_success"])
                    with self.assertRaises(RuntimeError):
                        session.step(call("ready"))

    def test_preview_defaults_to_interactive_and_keeps_explicit_selection(self):
        from experiments.four_systems.ol_v1_id_only import OriginalLetter
        from multi_select import messages
        from multi_select.__main__ import main as preview

        for instance in ("GB01", "PR01", "MR01", "OL01"):
            env = OriginalLetter(instance) if instance.startswith("OL") else Env(instance)
            case = env.tests[0]
            expected = env.case_opening(case, "given_rules", env.rules(), show_step_rewards=False)
            selection = messages(instance, case["id"], "given_rules")
            self.assertNotEqual(expected, selection)
            for args, opening in (([], expected), (["--protocol", "interactive"], expected),
                                  (["--protocol", "selection"], selection)):
                argv = ["multi_select", "messages", instance, case["id"], "--condition", "given_rules", *args]
                with self.subTest(instance=instance, args=args), patch("sys.argv", argv), redirect_stdout(StringIO()) as out:
                    preview()
                self.assertEqual(json.loads(out.getvalue()), opening)

    def test_given_rules_gb_uses_observed_box_after_rules_and_live_calls(self):
        from gift_box_env.dataset import OBSERVED_BOX_PROMPT, with_next_action
        from multi_select.interactive import opening

        env = Env("GB01")
        qid = "Q04"
        case = next(q for q in env.tests if q["id"] == qid)
        rules = env.rules()
        target = json.loads((instance_dir("GB01") / "private/answers.json").read_bytes())[qid]
        original = env.case_opening(case, "given_rules", rules, show_step_rewards=False, turn_prompt=None)
        expected = {**original[1], "content": with_next_action(original[1]["content"], case["initial"]["box"])}
        self.assertEqual(opening("GB01", qid, "given_rules"), [original[0], expected])
        for method, context in (("direct", ""), ("direct20", ""), ("skill", "Frozen skill")):
            plain = env.case_opening(case, method, context, show_step_rewards=False, turn_prompt=None)
            actual = env.case_opening(case, method, context, show_step_rewards=False)
            self.assertEqual(actual[1]["content"], with_next_action(plain[1]["content"], case["initial"]["box"]))
        for feedback in ("hidden", "step"):
            with self.subTest(feedback=feedback), TemporaryDirectory() as tmp:
                out = Path(tmp) / "run"
                replies = ["invalid JSON", *map(json.dumps, successful_actions("GB01", case, target))]
                actions = iter(replies)
                observed = []

                def generate(messages, budget, metadata):
                    if not observed:
                        self.assertEqual(messages[-1], expected)
                    else:
                        content = messages[-1]["content"]
                        observation, _ = content.split("\n\nObserved box now:", 1)
                        event = json.loads(observation.split("\n", 1)[1])
                        self.assertEqual(content, with_next_action(observation, event["box"]))
                        self.assertEqual(event["box"], target[:len(observed) - 1])
                        self.assertEqual("reward" in event, feedback == "step")
                    observed.append(messages[-1])
                    return SimpleNamespace(final=next(actions), closed=True, finish="stop")

                args = ["eval", "multi_select", "GB01", "given_rules", "--case", qid, "--base-url", "http://fixture/v1",
                        "--feedback", feedback, "--out", str(out), "--model", "offline_replay"]
                with patch("sys.argv", args), patch("evaluation.baseline_eval.chat_turn", scripted_chat(generate)):
                    main()
                self.assertEqual(len(observed), len(replies))
                self.assertEqual(json.loads((out / "metrics.json").read_bytes())["turn_prompt"], OBSERVED_BOX_PROMPT)
                result = json.loads((out / "native" / "given_rules" / "cases" / qid / "RESULT.json").read_bytes())
                self.assertTrue(result["exact"])

    def test_ol_opens_with_section_selection_and_a_visible_draft_after_references(self):
        from multi_select.interactive import opening
        from onboarding_letter_env.core import with_next_action

        env = Env("OL04")
        case = env.tests[0]
        rules = env.rules()
        self.assertIn("- a: always", rules)
        self.assertIn("- d: when normally_remote=true or company_equipment=false", rules)
        self.assertEqual(rules.count(": when "), 7)
        self.assertNotIn(": never", rules)
        for method, context in (("direct", ""), ("given_rules", rules), ("direct20", ""), ("skill", "Frozen skill")):
            with self.subTest(method=method):
                plain = env.case_opening(case, method, context, show_step_rewards=False, turn_prompt=None)
                system, *demos, user = env.case_opening(case, method, context, show_step_rewards=False)
                self.assertEqual(demos, [])
                if method == "direct20":
                    self.assertIn(env.induction()[1]["content"], user["content"])
                self.assertIn("Select the section IDs", system["content"])
                self.assertNotIn("fills in employee details", system["content"] + user["content"])
                self.assertIn("task_success", system["content"])
                self.assertEqual(system["content"].count("observation.reward"), 1)
                self.assertEqual(rules in user["content"], method == "given_rules")
                self.assertEqual(user["content"], with_next_action(plain[-1]["content"], [], 12))
                self.assertEqual(user["content"].count("Current draft: []"), 1)
                self.assertIn("Skip IDs already in the draft.", user["content"])
                if method == "given_rules":
                    self.assertEqual(opening(env.inst, case["id"], method), [system, user])
                    self.assertIn(rules + "\n\nCurrent draft: []", user["content"])

    def test_cli_exports_native_history_and_only_the_requested_feedback(self):
        with TemporaryDirectory() as tmp:
            for family in ('GB', 'PR', 'MR', 'OL'):
                instance = family + '01'
                case = Env(instance).tests[0]
                target = json.loads((instance_dir(instance) / 'private/answers.json').read_bytes())[case['id']]
                actions = successful_actions(instance, case, target)
                for mode in ('hidden', 'step'):
                    with self.subTest(instance=instance, feedback=mode):
                        out = Path(tmp) / instance / mode
                        model = ScriptedModel(['invalid JSON', None, *map(json.dumps, actions)])
                        argv = ['eval', 'multi_select', instance, 'direct', '--case', case['id'], '--base-url', 'http://fixture/v1',
                                '--out', str(out), '--feedback', mode, '--model', 'offline_replay']
                        with (patch('sys.argv', argv),
                              patch('evaluation.baseline_eval.chat_turn', scripted_chat(model.generate)),
                              redirect_stdout(StringIO())):
                            main()
                        self.assertEqual(json.loads((out / 'metrics.json').read_bytes())['settings']['temperature'], 0.0)
                        system, first = model.first_messages
                        prompt = system['content']
                        self.assertTrue(first['content'].startswith('# '))
                        self.assertIn('12 calls', first['content'])
                        self.assertIn('work order', prompt)
                        self.assertEqual('only after a successful pack call' in prompt, family == 'GB')
                        for observation in model.observations:
                            for field in observation:
                                self.assertIn(field, prompt)
                            if family == 'PR':
                                for field in observation['observation']:
                                    self.assertIn('observation.' + field, prompt)
                        self.assertIn('Only open permits another action.' if family != 'PR' else 'When done is true', prompt)
                        self.assertIn('top-level reward' if mode == 'step' else 'Live tool results omit reward', prompt)
                        if mode == 'step':
                            self.assertNotIn('omits process rewards', prompt)
                        example, = [line for line in prompt.splitlines() if line.startswith('{"tool":')]
                        self.assertEqual(set(json.loads(example)), {'tool', 'arguments'})
                        trace = json.loads((out / 'native/direct/cases' / case['id'] / 'trajectory.json').read_bytes())
                        folder = out / 'native/direct/cases' / case['id']
                        self.assertEqual(trace, json.loads((folder / 'trajectory.json').read_bytes()))
                        self.assertEqual(trace.keys(), histories(instance)[0].keys())
                        if family == 'OL':
                            from onboarding_letter_env.core import OBSERVED_DRAFT_PROMPT, with_next_action
                            self.assertEqual(json.loads((out / 'metrics.json').read_bytes())['turn_prompt'], OBSERVED_DRAFT_PROMPT)
                            for content, event in zip(model.turns[1:], model.observations, strict=True):
                                observation = content.split('\n\nCurrent draft:', 1)[0]
                                self.assertEqual(content, with_next_action(observation, event['draft'], event['calls_left']))
                            self.assertIn('Current draft: []', model.turns[2])
                            self.assertIn('Current draft: ' + json.dumps(list(target)), model.turns[-1])
                            self.assertNotIn("messages", trace)
                            self.assertIn("request", trace["initial"])
                            self.assertEqual(trace["outcome"]["process_points"],
                                             sum(s["observation"]["reward"] for s in trace["steps"]))
                            self.assertNotIn('write_section', prompt)
                            self.assertIn('add_section', prompt)
                            self.assertEqual(trace['steps'][-1]['observation']['draft'], list(target))
                        self.assertTrue(trace.get('outcome', trace)['task_success'])
                        self.assertEqual([s['action'] for s in trace['steps']], ['invalid JSON', None, *actions])
                        labels = [s['observation']['reward'] for s in trace['steps']]
                        self.assertEqual(labels[:2], [0, 0])
                        self.assertEqual(labels[-1], 0)
                        result = json.loads((folder / 'RESULT.json').read_bytes())
                        self.assertEqual(sum(labels), result['process_points'])
                        self.assertEqual(len(model.observations), len(trace['steps']) - 1)
                        for live, step in zip(model.observations, trace['steps'][:-1], strict=True):
                            expected = dict(step['observation'])
                            if mode == 'hidden':
                                expected.pop('reward')
                            self.assertEqual(live, expected)
                            self.assertFalse({'task_success', 'max_points', 'cumulative_reward'} & live.keys())

    def test_cached_episode_is_bound_to_the_skill_in_the_user_message(self):
        env = Env('GB01')
        case = env.tests[0]
        skill = 'Inspect the gift before packing.'
        target = json.loads((instance_dir('GB01') / 'private/answers.json').read_bytes())[case['id']]
        with TemporaryDirectory() as tmp:
            env.base = Path(tmp)
            model = ScriptedModel(map(json.dumps, successful_actions('GB01', case, target)))
            result = env.play('skill', case, skill, model)
            system, user = model.first_messages
            self.assertNotIn(skill, system['content'])
            from gift_box_env.dataset import with_next_action
            reference = env.first_user(case)['content'] + '\n\n### Reference material (skill)\n\n' + skill
            self.assertEqual(user['content'], with_next_action(reference, case['initial']['box']))
            self.assertTrue(model.observations)
            self.assertTrue(all('reference_context' not in row for row in model.observations))
            cached = env.play('skill', case, skill, ScriptedModel([]))
            self.assertEqual(cached, result)
            with self.assertRaisesRegex(ValueError, 'different executor prompt'):
                env.play('skill', case, 'A different frozen skill.', ScriptedModel([]))

    def test_pr_extra_brace_allows_a_counted_retry(self):
        env = Env('PR01')
        case = next(q for q in env.tests if q['id'] == 'Q12')
        session, _ = env.start(case)
        app = case['initial']['application']['application_id']
        inspect = json.dumps(call('inspect', application_id=app, check_id='F'))
        rejected, following, done = env.step(session, inspect + '}', True)
        self.assertFalse(done)
        self.assertEqual(rejected['remaining_calls'], 11)
        self.assertIn('Extra closing brace', json.loads(following.split('\n', 1)[1])['observation']['error'])
        self.assertEqual(session.env.points, 0)
        self.assertNotIn('evidence_id', rejected['observation'])
        accepted, _, _ = env.step(session, inspect, True)
        self.assertEqual(accepted['observation']['evidence_id'], 'V1')
        self.assertEqual(session.env.points, 1)
        unknown, _, _ = env.step(session, json.dumps(call('missing_tool')), True)
        self.assertEqual(unknown['observation']['error'], 'unknown tool')
        extra_call, _, _ = env.step(session, inspect + inspect, True)
        self.assertNotIn('Extra closing brace', extra_call['observation']['error'])
        for _ in range(extra_call['remaining_calls']):
            last, _, done = env.step(session, inspect + '}', True)
        self.assertTrue(done)
        self.assertEqual(last['remaining_calls'], 0)
        self.assertNotIn('resend the call', last['observation']['error'])

    def test_budget_failure_is_a_complete_labeled_trajectory(self):
        with TemporaryDirectory() as tmp:
            for family in ('GB', 'PR', 'MR', 'OL'):
                env = Env(family + '02')
                env.base = Path(tmp) / env.inst
                model = ScriptedModel(['invalid JSON'] * 12)
                with redirect_stdout(StringIO()):
                    result = env.play('direct', env.tests[1], '', model)
                if family == 'OL':
                    self.assertEqual(len(model.turns), 12)
                    self.assertIn('One call remains. Send submit now.', model.turns[-1])
                    self.assertNotIn('One call remains.', model.turns[-2])
                record = json.loads((env.base / 'direct/cases/Q02/trajectory.json').read_bytes())
                self.assertEqual(len(record['steps']), 12)
                self.assertFalse(record.get('outcome', record)['task_success'])
                self.assertEqual(result['process_points'], 0)
