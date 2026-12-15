"""One ordered classification proposal for all submissions in a Boolean instance."""
from collections import Counter, defaultdict
from copy import deepcopy
from itertools import permutations, product
import re

from jsonschema import Draft7Validator

from .. import boolean_evidence
from ..python_replay import l2_refinement as baseline
from . import action_rules


PROPOSE = """Infer a single ordered decision list for this instance. Compare all
twenty independent inputs across the buckets. Derive a through f for each input
using the public definitions. Each bucket groups inputs by submitted label and
Boolean correct. Treat the L1 skills as hypotheses. Prefer observations when a
skill disagrees. A true result fixes the winning label. A false result excludes
only the submitted label for that input. A label may have no confirmed examples.

Find the simplest policy consistent with the evidence and public condition
syntax. Check overlaps in order. An earlier match can mask a later true
condition. Do not use label order, frequency, IDs or correctness as features.
Where explanations tie, give one best hypothesis and describe consequential
alternatives in unresolved.

Return JSON with rules and unresolved. In rules put one rule with id "R1" and
event {"submitted":"*"}. Write exactly four branches in priority order.
Use when for each of three conditions, followed by when="default".
Use lowercase fact letters a through f exactly once in total.
Use uppercase AND and OR, with parentheses for mixed operators. Set each effect
to one exact allowed label, using all four labels once. Cite relevant bucket
IDs only in supporting_buckets, including elimination evidence when needed."""


FACTS = "abcdef"
COMMON = ("X", "X AND Y", "X OR Y", "X AND Y AND Z", "X OR Y OR Z")
MIXED = {
    "MX": ("(X AND Y) OR Z",),
    "OD": (),
    "CO": ("X AND (Y OR Z)", "X OR (Y AND Z)"),
    "HT": ("X AND (Y OR Z)", "X OR (Y AND Z)"),
}


def syntax(prefix):
    forms = ", ".join(COMMON + MIXED[prefix])
    return (f"Allowed {prefix} condition templates are {forms}. Replace X, Y and Z with distinct "
            "lowercase facts. Use positive facts only. Never write NOT, is false or a fourth fact. "
            "Use two facts per condition or split the six facts into groups of 1, 2 and 3 in any order.")


def conditions(prefix):
    """Enumerate the public choices for a single branch, independent of the evidence."""
    for form in COMMON + MIXED[prefix]:
        slots = re.findall("[XYZ]", form)
        for letters in permutations(FACTS, len(slots)):
            yield form.translate(str.maketrans(dict(zip(slots, letters))))


def normalize(condition, prefix):
    """Remove redundant grouping without changing the scope of mixed operators."""
    tokens = re.findall(r"[()]|[^\s()]+", condition)
    if any(token.lower() in ("not", "false") for token in tokens):
        raise ValueError("negation is not allowed")
    groups = [[]]
    need_fact = True
    for token in tokens:
        if token == "(" and need_fact:
            groups.append([])
        elif token == ")" and not need_fact and len(groups) > 1:
            parts = groups.pop()
            groups[-1].append(parts[0] if len(parts) == 1 else "(" + " ".join(parts) + ")")
        elif need_fact and len(token) == 1 and token in FACTS:
            groups[-1].append(token)
            need_fact = False
        elif not need_fact and token in ("AND", "OR"):
            groups[-1].append(token)
            need_fact = True
        else:
            raise ValueError(f"unexpected token {token!r}")
    if len(groups) != 1 or need_fact:
        raise ValueError("unbalanced parentheses or missing fact")
    if "AND" not in tokens or "OR" not in tokens:
        return " ".join(t for t in tokens if t not in ("(", ")"))
    parts = groups[0]
    text = parts[0][1:-1] if len(parts) == 1 else " ".join(parts)
    # The MX public grammar explicitly gives AND precedence over OR.
    if prefix == "MX":
        text = re.sub(r"^([a-f] AND [a-f]) OR ([a-f])$", r"(\1) OR \2", text)
    return text


def evidence(cards, records, labels):
    """Keep all alternatives, including labels absent from historical actions."""
    members = defaultdict(list)
    for record in records:
        members[record["bucket_id"]].append(record["source"])
    buckets = []
    for card in cards:
        bid = card["bucket_id"]
        observed = boolean_evidence.induction_bucket(dict(event=card["event"], evidence=members[bid]))
        buckets.append(dict(bucket_id=bid, skill=card["skill"], **observed))
    return dict(allowed_labels=labels, buckets=buckets)


def proposal(prefix, cards, labels):
    schema = action_rules.policy_schema({"submitted": "*"}, cards)
    branches = schema["properties"]["rules"]["items"]["properties"]["branches"]
    branches.update(minItems=4, maxItems=4)
    branches["items"]["properties"]["effect"] = {"enum": labels}
    # The decoder emits canonical strings. Accept equivalent formatting on input
    # and report concise errors instead of printing hundreds of enum entries.
    structure = Draft7Validator(deepcopy(schema))
    choices = list(conditions(prefix))
    branches["items"]["properties"]["when"] = {"enum": [*choices, "default"]}
    allowed = set(choices)

    def validate(policy):
        structural = [f"{e.json_path} {e.message}" for e in structure.iter_errors(policy)]
        # Bad citations or extra fields can coexist with incorrect conditions.
        # Only skip the grammar checks if there is no complete list to inspect.
        try:
            rule, = policy["rules"]
            rows = rule["branches"]
            readable = len(rows) == 4 and all(isinstance(b[k], str) for b in rows for k in ("when", "effect"))
        except (KeyError, TypeError, ValueError):
            readable = False
        if not readable:
            raise ValueError("\n".join(structural))
        problems = []
        facts = Counter()
        normalized = []
        for index, branch in enumerate(rows[:3], 1):
            raw = branch["when"]
            facts.update(re.findall(r"\b[a-f]\b", raw))
            try:
                text = normalize(raw, prefix)
                if text not in allowed:
                    raise ValueError("use a permitted template with 1 to 3 distinct facts")
                normalized.append(dict(branch, when=text))
            except ValueError as error:
                problems.append(f"Branch {index} {raw!r} is invalid ({error}).")
        if rows[3]["when"].strip().lower() != "default":
            problems.append('Branch 4 must have when="default".')
        for kind, letters in (("Missing", [x for x in FACTS if not facts[x]]),
                              ("Repeated", [x for x in FACTS if facts[x] > 1])):
            if letters:
                problems.append(f"{kind} facts include " + ", ".join(letters) + ".")
        fields = ["when"] if problems else []
        effects = Counter(b["effect"] for b in rows)
        if set(effects) != set(labels):
            missing = [label for label in labels if not effects[label]]
            repeated = [label for label, n in effects.items() if n > 1]
            problems.append(f"Use each label once. Missing {missing}, repeated {repeated}.")
            fields.append("effect")
        if structural or problems:
            message = "\n".join([*structural, *problems, syntax(prefix)])
            if structural:
                raise ValueError(message)
            raise baseline.RuleFieldError(message, {"branches": fields})
        normalized.append(dict(rows[3], when="default"))
        return dict(policy, rules=[dict(rule, branches=normalized)])

    return schema, validate


def layouts(prefix):
    """Number the six fact slots across all three conditions in priority order."""
    for forms in product(COMMON + MIXED[prefix], repeat=3):
        layout = " | ".join(forms)
        if len(re.findall("[XYZ]", layout)) == len(FACTS):
            slots = iter("123456")
            yield re.sub("[XYZ]", lambda _: next(slots), layout)


def repair(context, prefix, evidence, policy, error):
    """Constrain a retry jointly across branches while retaining the original citations."""
    fields = error.fields["branches"]
    properties = {}
    instruction = ["Correct the reported errors using the training evidence. Return only the requested "
                   "fields. Preserve branch priority, citations and all valid fields."]
    if "when" in fields:
        properties["layout"] = {"enum": list(layouts(prefix))}
        properties["fact_order"] = {"enum": ["".join(p) for p in permutations(FACTS)]}
        instruction.append(
            "Choose a layout of three conditions separated by | and a fact_order string using abcdef "
            "in any order, once each. Each number in layout selects that position of fact_order, "
            "starting at 1. For example, layout '1 AND 2 | 3 OR 4 | 5 AND 6' and fact_order 'badcfe' "
            "give b AND a, d OR c, f AND e. Branch 4 is always the default.")
    if "effect" in fields:
        properties["label_order"] = {"enum": [list(p) for p in permutations(evidence["allowed_labels"])]}
        instruction.append("Give label_order as all four allowed labels in branch order, default last.")
    payload = dict(evidence, rejected_candidate=policy, validation_error=str(error))
    prompt = boolean_evidence.messages(context, "\n".join(instruction), payload)

    def assemble(edits):
        rule, = policy["rules"]
        rows = [dict(branch) for branch in rule["branches"]]
        if "when" in fields:
            order = str.maketrans("123456", edits["fact_order"])
            terms = edits["layout"].translate(order).split(" | ")
            for branch, term in zip(rows, [*terms, "default"], strict=True):
                branch["when"] = term
        if "effect" in fields:
            for branch, label in zip(rows, edits["label_order"], strict=True):
                branch["effect"] = label
        return dict(policy, rules=[dict(rule, branches=rows)])

    return prompt, baseline.object_schema(properties), assemble


def render(policy):
    rule, = policy["rules"]
    lines = ["Apply the first matching condition. Use the default if none matches.", ""]
    for index, branch in enumerate(rule["branches"], 1):
        lines.append(f"{index}. {branch['when'].strip()} -> {branch['effect']}")
    if policy["unresolved"]:
        lines.extend(["", "## Unresolved", "", *("- " + note for note in policy["unresolved"])])
    return "\n".join(lines) + "\n"
