"""Offline parser boundary and historical-text checks. Never executes historical actions."""
import argparse
import hashlib
import json
from pathlib import Path

from .catalog import validate
from .run_qwen import (ACTION_PARSER_VERSION, LEGACY_PARSER_VERSION, parse_decision,
                       parse_decision_record, split_output, write)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--history", type=Path)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError("fresh offline check directory required")
    if args.history:
        assert args.history.resolve() not in args.out.resolve().parents
        assert args.history.resolve() != args.out.resolve()
    args.out.mkdir(parents=True)

    action = {"name": "get_person", "arguments": {"person_id": "P_literal_{brace}_and_\"quote\""}}
    full = {"thought": "optional text with } and {", "action": action}
    minimal = {"action": action}
    cases = []

    def check(label, text, expected=None, ignored="", missing=False):
        result = parse_decision_record(text)
        assert result["accepted"] == (expected is not None), (label, result)
        assert result["raw_final_sha256"] == hashlib.sha256(text.encode("utf-8")).hexdigest()
        if expected is not None:
            assert result["decision"] == expected, label
            assert result["ignored_trailing_text"] == ignored, label
            assert result["missing_optional_thought"] == missing, label
            assert result["accepted_with_tolerance"] == (bool(ignored) or missing), label
        else:
            assert result["decision"] is None and result["error"] is not None, label
        cases.append({"name": label, "expected_accept": expected is not None, "passed": True})

    for obj in [full, minimal]:
        missing = "thought" not in obj
        for suffix in ["", "}", " } \n }\t}"]:
            text = json.dumps(obj, ensure_ascii=False)
            check(f"optional={missing};suffix={suffix!r}", text+suffix, obj, suffix, missing)
        check(f"whitespace_only;optional={missing}", " \n"+json.dumps(obj)+"\n ", obj, missing=missing)
    check("code_fence", "```json\n"+json.dumps(full)+"}\n```", full, "}")
    for suffix in [" {}", "\n"+json.dumps(minimal), "garbage", "]", "};", "} // comment", "}x", "}\n```", "}<tool_call>"]:
        check("reject_suffix="+repr(suffix), json.dumps(full)+suffix)
    for label, text in [
        ("incomplete_object", json.dumps(full)[:-1]),
        ("incomplete_string", '{"action":{"name":"get_person","arguments":{"person_id":"P_'),
        ("leading_prose", "Here is the action: "+json.dumps(full)),
        ("root_array", json.dumps([full])+"}"),
        ("root_string", json.dumps("action")+"}"),
        ("missing_action", '{"thought":"text"}'),
        ("unexpected_top_level_key", json.dumps({**full, "other": 1})),
        ("invalid_thought_type", json.dumps({"thought": None, "action": action})),
        ("invalid_action_type", '{"action":[]}'),
        ("missing_name", '{"action":{"arguments":{}}}'),
        ("missing_arguments", '{"action":{"name":"get_person"}}'),
        ("invalid_arguments_type", '{"action":{"name":"get_person","arguments":"{}"}}'),
        ("duplicate_action", '{"action":{},"action":'+json.dumps(action)+'}'),
        ("duplicate_argument", '{"action":{"name":"get_person","arguments":{"person_id":"P1","person_id":"P2"}}}'),
        ("non_JSON_constant", '{"action":{"name":"get_person","arguments":{"person_id":NaN}}}'),
        ("empty_text", ""),
    ]:
        check(label, text)

    # A wrong decision stays wrong; no task, world, gold or ID lookup enters parsing.
    wrong = {"action": {"name": "submit_answer", "arguments": {"answer": {"order_id": "WRONG", "email": "wrong@example.com"}}}}
    check("wrong_answer_not_corrected", json.dumps(wrong)+"}", wrong, "}", True)
    for name, arguments in [("get_person", {}), ("unknown_tool", {})]:
        obj = {"action": {"name": name, "arguments": arguments}}
        check("tool_validation_still_required:"+name, json.dumps(obj)+"}", obj, "}", True)
        try:
            validate(name, arguments)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid tool invocation accepted by environment schema")

    # Never derive an action from an unclosed native reasoning block.
    _, final, unclosed = split_output({"content": "<think>"+json.dumps(full)}, True, "length")
    assert unclosed and not final

    historical = []
    unchanged = True
    if args.history:
        frozen = {p: digest(p) for p in args.history.rglob("*") if p.is_file()}
        for path in sorted((args.history / "cases").glob("Q*/steps/*/separated_final_answer.txt")):
            text = path.read_text(encoding="utf-8")
            try:
                original = parse_decision(text, LEGACY_PARSER_VERSION)
            except (ValueError, TypeError, KeyError):
                original = None
            parsed = parse_decision_record(text)
            assert parsed["accepted"], str(path)
            prefix, _ = json.JSONDecoder().raw_decode(text.strip())
            assert parsed["decision"] == prefix, str(path)
            if original is not None:
                assert parsed["decision"] == original and not parsed["accepted_with_tolerance"]
            historical.append({"case": path.parents[2].name, "step": path.parent.name,
                               "legacy_accepted": original is not None, "parse": parsed})
        assert len(historical) == 133
        assert sum(not row["legacy_accepted"] for row in historical) == 57
        assert sum(row["parse"]["ignored_closing_braces"] > 0 for row in historical) == 55
        assert sum(row["parse"]["missing_optional_thought"] for row in historical) == 2
        unchanged = all(digest(p) == h for p, h in frozen.items())
        assert unchanged
        write(args.out / "historical_text_parses.json", historical)

    report = {"passed": True, "parser_version": ACTION_PARSER_VERSION, "actual_model_calls": 0,
              "HTTP_calls": 0, "environment_actions_executed": 0, "boundary_checks": len(cases),
              "historical_texts_checked": len(historical),
              "historical_legacy_rejections_now_parseable": sum(not row["legacy_accepted"] for row in historical),
              "historical_files_unchanged": unchanged, "action_values_unchanged": True,
              "unclosed_thinking_not_parsed": True, "not_a_model_rerun_or_rescore": True}
    write(args.out / "BOUNDARIES.json", cases)
    write(args.out / "CHECKS.json", report)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
