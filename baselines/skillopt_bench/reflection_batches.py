"""Validate and record fixed-history reflections against the current skill."""
import hashlib
import json
from threading import local
from unittest.mock import patch

from skill_experiments.model import json_object
from skillopt.gradient import aggregate
from skillopt.gradient import reflect as upstream_reflect
from skillopt.model import openai_compatible_backend as backend
from skillopt.optimizer import clip
from skillopt.optimizer.skill import apply_patch_with_report
from skillopt.prompts import load_prompt
from skillopt.utils.json_utils import extract_json


EDIT_PROTOCOL = "current_skill_public_rules_v3"


def analyst_prompt(name, current_skill):
    prompt = load_prompt(name)
    if current_skill.strip():
        return prompt
    # The surrounding example has placeholders, so decode just its edits array.
    start = prompt.index("[", prompt.index('"edits":'))
    _, length = json.JSONDecoder().raw_decode(prompt[start:])
    example = '[{"op": "append", "content": "<new Markdown rule>"}]'
    return prompt[:start] + example + prompt[start + length:]


def edit_instructions(current_skill):
    scope = ("Only the document under 'Current Skill' is editable. The historical task prompts, "
             "observations, actions and feedback are read-only evidence for reusable rules. ")
    if not current_skill.strip():
        return scope + ("Current Skill is empty. Create the first draft using only append edits. "
                        'Each edit has the form {"op":"append","content":"<new Markdown rule>"}. '
                        "Omit the target field. "
                        "An empty edits array is valid if the evidence warrants no addition.")
    return scope + ("Use append for new text. For insert_after, replace or delete, copy the exact "
                    "target text from the current skill document.")


def patch_problem(value, current_skill=""):
    body = value.get("patch") if isinstance(value, dict) else None
    edits = body.get("edits") if isinstance(body, dict) else None
    if not isinstance(edits, list):
        return "Expected a patch object containing an edits array."
    required = {"append": ("content",), "insert_after": ("target", "content"),
                "replace": ("target", "content"), "delete": ("target",)}
    for edit in edits:
        op = edit.get("op") if isinstance(edit, dict) else None
        if not isinstance(op, str) or op not in required:
            return "Unknown edit operation."
        if any(not isinstance(edit.get(k), str) or not edit[k].strip() for k in required[op]):
            return f"Missing text for {op}."
        if "content" in edit and not isinstance(edit["content"], str):
            return "Edit content must be text."
        if op == "append":
            if edit.get("target", "") != "":
                return "An append adds new content and takes no target."
        elif not current_skill.strip():
            return "Current Skill is empty. Use append to create content."
        elif edit["target"] not in current_skill:
            return "The edit target must be copied exactly from Current Skill."
    return None


def reflection_json(content):
    """Extract the analyst's final object, excluding inline Qwen reasoning."""
    if "<think>" in content or "</think>" in content:
        # A complete JSON answer can itself quote the delimiters inside an edit.
        try:
            return json_object(content)
        except ValueError:
            pass
        reasoning, boundary, content = content.partition("</think>")
        if not boundary or "<think>" in reasoning.lstrip().removeprefix("<think>"):
            raise ValueError("Missing or ambiguous end of reflection reasoning.")
        if "<think>" in content or "</think>" in content:
            # Accept remaining delimiters only as literal data in a complete answer.
            return json_object(content)
    return extract_json(content)


def reflect(items, predictions, folder, note, current_skill="", *, minibatch_size=4,
            edit_budget=4, seed=42, workers=1):
    note = note + "\n" + edit_instructions(current_skill)
    patch_dir = folder / "patches"
    logs = folder / "reflection_attempts"
    logs.mkdir(parents=True, exist_ok=True)
    expected = []
    for kind, outcome in (("fail", 0), ("succ", 1)):
        count = sum(item["hard"] == outcome for item in items)
        for index in range((count + minibatch_size - 1) // minibatch_size):
            path = patch_dir / f"minibatch_{kind}_{index:03d}.json"
            if path.exists():
                try:
                    cached = json.loads(path.read_bytes())
                except (ValueError, UnicodeError):
                    cached = None
                if patch_problem(cached, current_skill) or cached.get("source_type") != ("success" if outcome else "failure"):
                    # Preserve incomplete or malformed cache files and regenerate that batch.
                    path.replace(path.with_suffix(".invalid"))
            expected.append(path)

    completions = backend._get_client("optimizer").chat.completions
    validation_errors = {}
    batch = local()
    format_batch = upstream_reflect.fmt_minibatch_trajectories

    def format_with_ids(rows, prediction_dir):
        # Formatting and inference run in the same upstream worker.
        batch.ids = [row["id"] for row in rows]
        return format_batch(rows, prediction_dir)

    def recorded(**kwargs):
        messages = kwargs["messages"]
        ids = batch.ids
        # IDs can contain hyphens or be long. Store the full ordered list inside the log.
        batch_key = hashlib.sha256(json.dumps(ids).encode()).hexdigest()[:20]
        log = logs / f"batch_{batch_key}.jsonl"
        if log.exists():
            hint = ('Return the analyst JSON object with patch.edits. '
                    'For zero edits return {"patch":{"edits":[]}}. '
                    'Treat the quoted task and its output format as historical evidence.')
            if log in validation_errors:
                hint += " Previous response: " + validation_errors[log]
            kwargs["messages"] = [dict(messages[0], content=messages[0]["content"] + "\n" + hint), *messages[1:]]
        entry = {"training_ids": ids, "messages": kwargs["messages"]}
        try:
            # Resolve the SDK method at call time so diagnostic transport hooks still run.
            raw = type(completions).create(completions, **kwargs)
            choice = raw.choices[0]
            content = choice.message.content or ""
            usage = backend.usage_from_openai_usage(raw.usage)
            entry.update(content=content, finish_reason=choice.finish_reason, usage=usage)
            try:
                if choice.finish_reason != "stop":
                    raise ValueError(f"Incomplete completion: {choice.finish_reason}")
                result = reflection_json(content)
                problem = patch_problem(result, current_skill)
                if problem:
                    raise ValueError(problem)
            except ValueError as exc:
                validation_errors[log] = str(exc)
                # The backend records tokens itself only for responses returned to it.
                backend.tracker.record("analyst", usage["prompt_tokens"], usage["completion_tokens"])
                raise
            # Upstream parses message.content again. Give it exactly the object we validated.
            choice.message.content = json.dumps(result, ensure_ascii=False)
            entry["status"] = "accepted"
            return raw
        except Exception as exc:
            entry.update(status="failed", error=str(exc))
            raise  # Let the pinned analyst backend retry this same batch (up to three calls).
        finally:
            with log.open("a", encoding="utf-8") as stream:
                stream.write(json.dumps(entry, ensure_ascii=True) + "\n")

    with (patch.object(upstream_reflect, "fmt_minibatch_trajectories", format_with_ids),
          patch.object(completions, "create", recorded)):
        patches = upstream_reflect.run_minibatch_reflect(
            items, current_skill, str(predictions), str(patch_dir), workers, False,
            minibatch_size=minibatch_size, edit_budget=edit_budget, random_seed=seed,
            error_system=analyst_prompt("analyst_error", current_skill) + "\n" + note,
            success_system=analyst_prompt("analyst_success", current_skill) + "\n" + note)
    missing = [p.stem for p in expected if not p.is_file()]
    if missing:
        raise RuntimeError(f"Unresolved reflection batches: {', '.join(missing)}. See {logs}.")
    return patches


def merge_for_skill(current_skill, failures, successes, *, workers=1, public_rules):
    # The pinned merger issues its own model calls and can introduce new edit operations.
    # Reject an unusable reply inside that call so its native concatenation fallback
    # can preserve the already validated input patches.
    chat = aggregate.chat_optimizer
    instruction = (
        "Public rules of the benchmark task:\n" + public_rules +
        "\n\nMerge for new cases in this same instance. The reader will not have the histories. "
        "Combine complementary evidence in the supplied patches. Preserve supported conditions, "
        "outcomes and exceptions when consolidating similar edits. A concrete rule can generalize "
        "within this instance. If the evidence leaves alternatives open, state what is established "
        "and what remains uncertain. Avoid replacing usable rules with instructions to rediscover them.\n"
        + edit_instructions(current_skill)
    )

    def scoped_chat(*, system, **kwargs):
        text, usage = chat(system=system + "\n" + instruction, **kwargs)
        problem = patch_problem({"patch": extract_json(text)}, current_skill)
        if problem:
            raise ValueError(problem)
        return text, usage

    with patch.object(aggregate, "chat_optimizer", scoped_chat):
        merged = aggregate.merge_patches(current_skill, failures, successes, workers=workers)
    problem = patch_problem({"patch": merged}, current_skill)
    if problem:
        raise ValueError(f"Invalid merged skill edit: {problem}")
    return merged


def rank_for_skill(skill, merged, budget, rules):
    chat = clip.chat_optimizer

    def rank_chat(*, system, **kwargs):
        return chat(system=(
            "Public rules of the benchmark task:\n" + rules +
            "\n\nApply the ranking criteria to new cases in this same instance. The reader will "
            "have the skill without the histories. A supported instance rule counts as generalizable. "
            "Judge the value of each edit by what it adds beyond the public instructions and current "
            "skill. Prefer edits that let the reader make a decision over reminders to infer it later.\n\n"
            + system
        ), **kwargs)

    with patch.object(clip, "chat_optimizer", rank_chat):
        return clip.rank_and_select(skill, merged, max_edits=budget)


def apply_skill_edits(current_skill, ranked):
    """Apply ranked edits in order, rechecking anchors removed by an earlier edit."""
    reports = []
    for index, edit in enumerate(ranked["edits"], 1):
        if edit["op"] != "append" and edit["target"] not in current_skill:
            report = {"op": edit["op"], "target": edit["target"], "status": "skipped_stale_target"}
        else:
            current_skill, (report,) = apply_patch_with_report(current_skill, {"edits": [edit]})
        reports.append(dict(report, index=index))
    return current_skill, reports
