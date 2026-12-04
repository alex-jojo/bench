"""The executable EASE rule representation, its Markdown renderer, and public replay."""
import json


RULE_PROMPT = """Infer up to three competing policies from the public evidence. Return
{"candidates":[{"explanation":"why this edit fits","rules":{...}}]}. Each rules
object is the complete revised policy, including earlier rules that still apply.
The program runs the rules and writes the Markdown. Only the rules determine predictions.
Use exclusively the supplied facts and allowed outputs. A condition is an array of
alternatives (OR). Each alternative is an object of fact-value equalities (AND).
For example [{"a":true,"b":true},{"c":true}] means (a AND b) OR c.
An empty array means never and [{}] means always. Use null for an unresolved default.
When evidence permits different explanations, propose alternatives in preference order.
On the latest trajectory, justify a change by an observed constraint. Use an earlier
unresolved record, if supplied, to repair a draft. Return an empty list if no edit is needed."""

BOOLEAN_SCHEMA = """Return rules as {"ordered":[{"when":[{"a":true}],"label":"<allowed label>"}],
"default":"<allowed label or JSON null>"}. First matching rule wins. Use positive
facts a through f and the task's public condition syntax. Use exact option text."""

SELECTION_SCHEMA = """Return rules as {"items":{"<visible item ID>":[{"<fact>":true}]},
"unlisted":null}. Each condition decides inclusion independently. Use actual Boolean
or string fact values. An omitted ID takes unlisted (true, false, or null).
A listed item's condition may also be null to mark its status unknown."""

PR_DOMAINS = {"settlement_region": {"domestic", "overseas"}, "settlement_channel": {"direct", "platform"},
              "data_access": {"none", "anonymous", "personal"}, "supplier_tier": {"standard", "premium"}}


def condition(expr, facts, boolean):
    if not isinstance(expr, list):
        raise ValueError("A condition must be an array of fact maps")
    for term in expr:
        if not isinstance(term, dict) or not term.keys() <= facts.keys():
            raise ValueError("Unknown fact in condition")
        for key, value in term.items():
            if type(value) is not type(facts[key]) or (boolean and value is not True):
                raise ValueError(f"Invalid condition value for {key}")
            if key in PR_DOMAINS and value not in PR_DOMAINS[key]:
                raise ValueError(f"Unknown policy attribute value for {key}")
    return expr


def render(rules, facts, allowed, boolean):
    def describe(expr):
        if expr is None:
            return "unresolved"
        if not expr:
            return "never"
        if {} in expr:
            return "always"
        return " OR ".join("(" + " AND ".join(
            f"{k} = {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(term.items())) + ")" for term in expr)

    if not isinstance(rules, dict):
        raise ValueError("Each candidate requires a rules object")
    if boolean:
        if (set(rules) != {"ordered", "default"} or not isinstance(rules["ordered"], list)
                or len(rules["ordered"]) > 3 or rules["default"] not in (*allowed, None)):
            raise ValueError("Supply ordered rules and an allowed default label or null")
        lines = ["Apply the first matching rule."]
        labels = {rules["default"]}
        for rule in rules["ordered"]:
            if (not isinstance(rule, dict) or set(rule) != {"when", "label"}
                    or rule["label"] not in allowed or rule["label"] in labels):
                raise ValueError("Each rule needs a distinct allowed label and a condition")
            labels.add(rule["label"])
            lines.append(f"- If {describe(condition(rule['when'], facts, True))}, return {rule['label']}.")
        lines.append("Otherwise: " + (rules["default"] or "unresolved") + ".")
    else:
        if (set(rules) != {"items", "unlisted"} or not isinstance(rules["items"], dict)
                or not rules["items"].keys() <= set(allowed)
                or (rules["unlisted"] is not None and type(rules["unlisted"]) is not bool)):
            raise ValueError("Supply conditions for visible item IDs and a Boolean or null unlisted default")
        lines = ["Apply each selection rule independently."]
        for key, expr in sorted(rules["items"].items()):
            if expr is not None:
                condition(expr, facts, False)
                if len({k for term in expr for k in term}) > 2:
                    raise ValueError("An item's condition may use at most two attributes")
            lines.append(f"- {key}: {describe(expr)}.")
        lines.append("Other items: " + {None:"unresolved", True:"always", False:"never"}[rules["unlisted"]] + ".")
    return "\n".join(lines)


def predict(rules, facts, catalog):
    def matches(expr):
        return any(all(facts[k] == v for k, v in term.items()) for term in expr)

    if "ordered" in rules:
        for rule in rules["ordered"]:
            if matches(rule["when"]):
                return rule["label"]
        return rules["default"]
    result = dict.fromkeys(catalog, rules["unlisted"])
    for key, expr in rules["items"].items():
        result[key] = None if expr is None else matches(expr)
    return result


def verify_rules(rules, case):
    facts, catalog, constraints = case
    prediction = predict(rules, facts, catalog)
    comparisons = [(c, c.check(prediction)) for c in constraints]
    verdict = "support" if comparisons else "unknown"
    for outcome, label in ((False, "contradict"), (None, "unknown")):
        if any(result is outcome for _, result in comparisons):
            verdict = label
            break
    return {"verdict": verdict, "prediction": prediction,
            "checks": [{**c.record(), "consistent": result} for c, result in comparisons]}
