"""Inspect an observation, render a mixed-suite model prompt, or score a response."""

import argparse
import json
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skill_experiments import bool_protocol


DATA = Path(__file__).resolve().parent / "data"
REPOSITORIES = ("CO01", "CO02")
FULL_REPOSITORIES = tuple(f"CO{number:02d}" for number in range(1, 13))
CONDITIONS = ("direct", "direct20", "given_rules")
SKILL_METHODS = ("qwen_one", "qwen_twenty", "qwen_merge20", "skillpyramid", "trace2skill", "bge_top5")
SUBMISSION = 'Return only a JSON object with one field named "team". Copy one team name exactly from options.'
DEFAULT_PROMPT_PROFILE = "public-structure"
PROMPT_PROFILES = (DEFAULT_PROMPT_PROFILE, "minimal")
SYSTEM_TASK = (
    "Choose the team that owns the single changed file under this repository's CODEOWNERS policy.\n"
    "Each question is independent. Submit once for the path in the Initial Observation.\n"
    'Return only {"team":"<one listed team>"}. Copy the team name exactly from the options.'
)
PUBLIC_STRUCTURE = (
    "The path encodes six Boolean facts: a = payments module, b = test file under sdk/tests/, "
    "c = generated directory, d = v2 directory, e = models directory, f = .py extension.\n"
    "Each repository has three ordered conditions and a default. The first true condition selects "
    "the team. If all three are false, use the default. The four outcomes map to four distinct teams.\n"
    "Each fact appears once across the three conditions. A condition can use one fact, two or three "
    "facts joined by AND or OR, or three facts in the form X AND (Y OR Z) or X OR (Y AND Z).\n"
    "In historical submissions, correct=true confirms the submitted team for that path. "
    "A false value rules out only the submitted team for that path."
)
HISTORY_GUIDANCE = "The reference contains 20 past submissions from this repository."
RULES_GUIDANCE = "Use the supplied CODEOWNERS file. The last matching line determines the team."


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_case(repository, case_id, *, suite12=False, mixed=False, balanced=False):
    if sum((suite12, mixed, balanced)) > 1:
        raise ValueError("Choose one repository suite.")
    repositories = FULL_REPOSITORIES if suite12 or mixed or balanced else REPOSITORIES
    if repository not in repositories:
        raise ValueError(f"Unknown repository in the selected suite: {repository}")
    directory = DATA
    if mixed:
        directory = DATA.with_name("data12_mixed")
    elif suite12:
        directory = DATA.with_name("data12")
    elif balanced:
        directory = DATA.with_name("data12_balanced")
    root = directory / repository
    for row in read_rows(root / "public" / "test12.jsonl"):
        if row["id"] == case_id:
            return root, row
    raise ValueError(f"Unknown question: {case_id}")


def observation(repository, case_id, condition="direct", *, suite12=False, mixed=False, balanced=False):
    if condition not in CONDITIONS:
        raise ValueError(f"Unknown condition: {condition}")
    root, case = load_case(repository, case_id, suite12=suite12, mixed=mixed, balanced=balanced)
    prompt = {key: case[key] for key in ("task", "path", "options")}
    prompt["submission"] = bool_protocol.OUTPUT if balanced else SUBMISSION
    if condition == "direct20":
        records = read_rows(root / "public" / "training20.jsonl")
        prompt["history"] = records if balanced else [
            {"path": record["path"], "submitted": record["submitted"], "correct": record["feedback"]["correct"]}
            for record in records
        ]
    elif condition == "given_rules" and balanced:
        prompt["rules"] = (root / "author/first_match_rules.txt").read_text(encoding="utf-8").rstrip()
    elif condition == "given_rules":
        prompt["CODEOWNERS"] = (root / "author" / "CODEOWNERS").read_text(encoding="utf-8")
    return prompt


def mixed_messages(repository, case_id, condition="direct", *, profile=DEFAULT_PROMPT_PROFILE, skill=None, balanced=False):
    """Render the native messages for a mixed or balanced case."""
    if profile not in PROMPT_PROFILES:
        raise ValueError(f"Unknown prompt profile: {profile}")
    is_skill = condition in SKILL_METHODS
    if is_skill and (not isinstance(skill, str) or not skill.strip()):
        raise ValueError("Supply the learned skill for this repository and method.")
    if not is_skill and skill is not None:
        raise ValueError("A skill reference is only valid in a skill condition.")
    source = observation(repository, case_id, "direct" if is_skill else condition, mixed=not balanced, balanced=balanced)
    if balanced:
        current = {key: source[key] for key in ("task", "path", "options")}
        kind, reference = "none", None
        if is_skill:
            kind, reference = "skill", skill
        elif condition == "given_rules":
            kind, reference = "rules", source["rules"]
        elif condition == "direct20":
            kind, reference = "experiences", source["history"]
        return bool_protocol.messages("CO", current, kind, reference, compact=profile == "minimal")
    instructions = [SYSTEM_TASK]
    if profile == "public-structure":
        instructions.append(PUBLIC_STRUCTURE)
    if condition == "direct20":
        history = "\n".join(json.dumps(row, ensure_ascii=False) for row in source["history"])
        guidance = HISTORY_GUIDANCE
        if profile == "minimal":
            guidance += " For each path, correct=true confirms the submitted team. correct=false rules out only that team for that path."
        instructions.extend([guidance, f'<reference_context kind="experiences">\n{history}\n</reference_context>'])
    elif condition == "given_rules" and balanced:
        instructions.append(f'<reference_context kind="rules">\n{source["rules"]}\n</reference_context>')
    elif condition == "given_rules":
        rules = source["CODEOWNERS"].rstrip("\n")
        instructions.extend([RULES_GUIDANCE, f'<reference_context kind="rules">\n{rules}\n</reference_context>'])
    elif is_skill:
        instructions.extend(["Use the skill learned from historical submissions for this repository.",
                             f'<reference_context kind="skill">\n{skill}\n</reference_context>'])
    elif profile == "minimal":
        instructions.append("Use only the current path and options.")
    else:
        instructions.append("Use the public structure and the current path to choose one of the listed teams.")
    current = {key: source[key] for key in ("task", "path", "options")}
    return [
        {"role": "system", "content": "\n\n".join(instructions)},
        {"role": "user", "content": "Initial Observation:\n" + json.dumps(current, ensure_ascii=False)},
    ]


def parse_team(answer, options):
    def unique_keys(pairs):
        fields = dict(pairs)
        if len(fields) != len(pairs):
            raise ValueError("Duplicate JSON key")
        return fields

    try:
        choice = json.loads(answer, object_pairs_hook=unique_keys)
    except (ValueError, RecursionError):
        return None
    if isinstance(choice, dict) and set(choice) == {"team"} and choice["team"] in options:
        return choice["team"]
    return None


def score(repository, case_id, answer, *, suite12=False, mixed=False, balanced=False):
    root, case = load_case(repository, case_id, suite12=suite12, mixed=mixed, balanced=balanced)
    parse = bool_protocol.parse_label if balanced else parse_team
    team = parse(answer, case["options"])
    key = json.loads((root / "author" / "answer_key.json").read_text(encoding="utf-8"))
    return {"valid": team is not None, "correct": team is not None and team == key[case_id]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("show", help="Print the raw observation for one question.")
    prompt = commands.add_parser("prompt", help="Print the mixed suite's system and user messages.")
    prompt.add_argument("repository", choices=FULL_REPOSITORIES)
    prompt.add_argument("case_id", help="Question ID, e.g. Q01")
    prompt.add_argument("--condition", choices=CONDITIONS + SKILL_METHODS, default="direct")
    prompt.add_argument("--skill-file", type=Path, help="Learned skill for this repository and method.")
    prompt.add_argument("--profile", choices=PROMPT_PROFILES, default=DEFAULT_PROMPT_PROFILE)
    prompt.add_argument("--balanced", action="store_true", help="Use the balanced 12-repository suite.")
    grade = commands.add_parser("score", help="Score a raw model response.")
    for command in (show, grade):
        suite = command.add_mutually_exclusive_group()
        suite.add_argument("--suite12", action="store_true", help="Use the original 12-repository suite.")
        suite.add_argument("--mixed", action="store_true", help="Use the mixed-rule 12-repository suite.")
        suite.add_argument("--balanced", action="store_true", help="Use the balanced 12-repository suite.")
        command.add_argument("repository", choices=FULL_REPOSITORIES)
        command.add_argument("case_id", help="Question ID, e.g. Q01")
    show.add_argument("--condition", choices=CONDITIONS, default="direct")
    grade.add_argument("--answer", required=True, help="Full JSON response to score")
    args = parser.parse_args()
    try:
        if args.command == "prompt":
            skill = args.skill_file.read_text(encoding="utf-8") if args.skill_file else None
            result = mixed_messages(args.repository, args.case_id, args.condition, profile=args.profile, skill=skill, balanced=args.balanced)
        elif args.command == "show":
            result = observation(args.repository, args.case_id, args.condition, suite12=args.suite12, mixed=args.mixed, balanced=args.balanced)
        else:
            result = score(args.repository, args.case_id, args.answer, suite12=args.suite12, mixed=args.mixed, balanced=args.balanced)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
