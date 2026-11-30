"""Deterministic, single-candidate month-end close environment (Python 3.10+)."""

from copy import deepcopy
from graphlib import TopologicalSorter
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TOOLS = ("refresh", "inspect", "publish")
SYSTEM = """Complete the reporting order using a valid minimal workflow inferred from any supplied experience, skill or rules.

Return one JSON object with one action per turn:
{"action":{"name":"<listed tool>","arguments":{"work_order_id":"<current ID>"}}}
For refresh, also include "sheet" in arguments. Use only the action field. Include the current work_order_id.

Contract:
- This instance has fixed, deterministic refresh effects. Each worksheet requires all of its direct inputs to be current. Named report packs also use AND acceptance conditions. These rules are fixed across orders in this instance.
- Each refresh records the current revision of the named worksheet. A local target requires that worksheet to be current. A named pack can require multiple current worksheets.
- All worksheets were current before the stated source corrections. A corrected source is current at its new revision. The correction makes all worksheets that depend on it, directly or indirectly, stale. Source revisions then stay fixed. Apply the supplied refreshes in the order listed when determining the starting state.
- A refresh updates only its named worksheet. A stale downstream worksheet stays stale until it is refreshed separately. Refreshing with a stale direct input permanently voids the only candidate and ends the order. Refreshing a current worksheet is legal and consumes one work unit. There is no repair, reset or replacement.
- After an upstream worksheet is refreshed, a downstream worksheet that became stale REMAINS STALE. Even when ALL of its direct inputs are now current, the downstream worksheet requires its OWN separate refresh before publication. This applies to supplied refreshes performed before your first turn as well as refreshes you perform. For example, if a correction made worksheets A and B stale, B depends on A, and only A has been refreshed, B is still stale. Refresh B separately to make B current.
- Each attempted tool call consumes one call. Each applied refresh, including one that voids the candidate, consumes one work unit. Inspection, invalid calls and publication consume no work units. With zero work units a refresh has no effect.
- Only listed tools are available. Their display order is not a refresh sequence. Independent legal orders are equally valid.
- Feedback reports the operation's outcome, whether the candidate has been voided, and remaining resources. It does not identify stale worksheets or missing inputs. Track the starting state and your own actions.
- Once the target is satisfied, use the specified submission tool. Every publication ends the order even if rejected. Publication checks the target without refreshing any worksheet.
- Historical actions, observations, rewards and scores refer to other orders. Use the current work_order_id for every action.

Evaluation reports final success and success with the fewest total calls, including publication. It also reports successful-call efficiency and the fraction of newly required worksheet refreshes plus correct publication completed. Supplied refreshes and unnecessary actions earn no new process credit. Earned credit is retained if a later refresh voids the candidate. The optimal-prefix score is an auxiliary diagnostic. No numeric score or minimum-call count is returned during execution."""

CLARIFIED_SYSTEM = """Complete the reporting order using as few calls as possible, including final publication.
Return exactly one JSON object containing an action with name and arguments. Even if you have planned several actions, send only the next one and wait for its observation before choosing another. Use only the action field.
Use the current work_order_id. For example, inspect takes {"action":{"name":"inspect","arguments":{"work_order_id":"<current ID>"}}}.
All worksheets existed and were current before the stated source corrections. Only the listed refreshes occurred after the corrections.
A worksheet depends on a fixed set of source revisions and worksheet revisions. An upstream correction can make multiple downstream worksheets stale. Source revisions stay fixed throughout the order.
Refreshing a sheet with all direct inputs current records its current revision. A refresh updates only the named worksheet. A downstream worksheet that became stale stays stale until you refresh it separately. Refreshing a current sheet is allowed and preserves its revision. Refreshing with any stale direct input irreversibly voids the only candidate.
A local release requires the named worksheet to be current. A named pack requires its instance-defined member worksheets to be current. Publishing checks the target without doing any refresh. Acceptance or rejection ends the order.
Every attempt consumes one call. Each applied refresh consumes one work unit, even if it voids the candidate. Inspection, invalid calls and publication consume no work units. With zero work units a refresh does nothing; publication remains available while calls remain.
Inspect reports whether the candidate has been voided and how many resources remain. A candidate can have stale worksheets while candidate_voided is false. Only publish checks whether all worksheets required for the target are current. Receipts do not reveal dependencies, missing sheets or live scores. Tool order and worksheet display order do not indicate a plan. Use only this order's starting facts and any reference context supplied."""


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def design_mechanism(instance):
    """Resolve a design policy. Only instances listed in the dataset index are playable."""
    spec = read_json(ROOT / "mechanisms.json")
    for pair in spec["pairs"]:
        if instance in pair["instances"]:
            graph = spec["base_parents"]
            upstream, sheet = pair["extra_edges"][pair["instances"].index(instance)]
            graph[sheet].append(upstream)
            return {"instance": instance, "sources": spec["sources"], "parents": graph,
                    "targets": spec["publication_targets"] | pair.get("additional_publication_targets", {})}
    raise ValueError(f"Unknown reporting policy: {instance}")


def tool_schema(name, sheets):
    properties = {"work_order_id": {"type": "string"}}
    descriptions = {"create": "Create one supporting worksheet from its template using the available ledger extract.",
                    "refresh": "Refresh one worksheet in the release candidate.",
                    "inspect": "Read candidate_voided and remaining resources. Only publish checks target readiness and ends the order.",
                    "publish": "Submit the stated publication target and end this order."}
    if name in ("refresh", "create"):
        properties["sheet"] = {"type": "string", "enum": sorted(sheets)}
    return {"type": "function", "function": {"name": name, "description": descriptions[name],
            "parameters": {"type": "object", "properties": properties,
                           "required": list(properties), "additionalProperties": False}}}


def public_initial(task):
    target = task["goal_key"]
    label = target.removeprefix("local:").replace("_", " ")
    target_text = f"Publish the {label} worksheet." if target.startswith("local:") else f"Publish the {label}."
    return {"work_order_id": task["work_order_id"], "target": target_text, "target_code": target,
            "submission_tool": "publish", "corrected_sources": list(task["corrected_sources"]),
            "supplied_refreshes": list(task["supplied_refreshes"]),
            "starting_stock": "All worksheets were current before the source corrections. "
                              "Only the listed supplied refreshes have been completed since, in the order shown.",
            "resources": {"release_candidates": 1, "work_units": task["initial_work_units"]},
            "remaining_calls": task["call_budget"], "listed_tool_order": list(task["tool_order"])}


def command(name, order_id, sheet=None):
    args = {"work_order_id": order_id}
    if sheet is not None:
        args["sheet"] = sheet
    return {"action": {"name": name, "arguments": args}}


def parse_action(final, usable):
    if not usable:
        raise ValueError("Incomplete final action")
    obj = json.loads(final)
    if not isinstance(obj, dict) or set(obj) - {"action", "thought"} or not isinstance(obj.get("thought", ""), str):
        raise ValueError("Return one JSON object containing the action")
    action = obj.get("action")
    if not isinstance(action, dict) or set(action) != {"name", "arguments"}:
        raise ValueError("Expected action.name and action.arguments")
    if not isinstance(action["name"], str) or not isinstance(action["arguments"], dict):
        raise ValueError("Invalid action structure")
    return action


class ScoredOrder:
    """Shared action protocol, budgets and grading for reporting orders."""

    def _start_scoring(self, *, show_process_score=False):
        self.show_process_score = show_process_score
        self.calls = 0
        self.earned = set()
        self.done = self.success = self.scrapped = False
        self.failure = None
        self.prefix = 0
        self.first_error = None
        self.steps = []

    @staticmethod
    def observation_message(observation):
        return json.dumps(observation, separators=(",", ":"))

    @property
    def process_score(self):
        return (len(self.earned) + int(self.success)) / self.minimum_calls

    def _public_state(self, status):
        return {"work_order_id": self.task["work_order_id"], "candidate_voided": self.scrapped,
                "work_units": self.work, "remaining_calls": self.max_calls - self.calls}

    def step(self, final, usable=True):
        if self.done:
            raise RuntimeError("Work order already ended")
        before = self._snapshot()
        previous_credit = len(self.earned)
        self.calls += 1
        error = action = None
        try:
            action = parse_action(final, usable)
        except (TypeError, ValueError, RecursionError) as exc:
            error = {"error": "invalid_action_format", "message": str(exc)}
        status = self._apply(action) if action is not None else "invalid_action_format"
        reward = len(self.earned) - previous_credit + int(self.success)
        if self.first_error is None:
            if reward:
                self.prefix += 1
            else:
                self.first_error = self.calls
        if not self.done and self.calls == self.max_calls:
            self.done = True
            self.failure = "call_budget_exhausted"
        operation = {"status": status, "irreversible_failure": self.scrapped}
        if status in ("refresh_recorded", "sheet_created"):
            operation["sheet"] = action["arguments"]["sheet"]
        observation = {"operation": operation, "work_order_ended": self.done,
                       "observation": self._public_state(status)}
        if self.show_process_score:
            observation["process_score"] = self.process_score
        if error:
            observation["format_error"] = error
        event = {"action": deepcopy(action), "observation": deepcopy(observation), "reward": reward,
                 "before_author_only": before, "after_author_only": self._snapshot(),
                 "failure_cause_author_only": self.failure}
        result = {"call": action, "parse_error": error, "observation": observation,
                  "backend_transition_author_only": event}
        self.steps.append(deepcopy(result))
        return result

    def grade(self):
        if not self.done:
            raise RuntimeError("Cannot grade an unfinished work order")
        return {"task_success": self.success, "work_order_ended": True,
                "success_and_optimal": self.success and self.calls == self.minimum_calls,
                "minimum_total_calls": self.minimum_calls, "actual_calls": self.calls,
                "qualified_call_efficiency": self.minimum_calls / self.calls if self.success else 0,
                "necessary_output_process_score": self.process_score,
                "new_required_outputs_completed": len(self.earned), "new_required_outputs_total": len(self.needed),
                "correct_submission": self.success, "scrapped": self.scrapped, "terminal_cause": self.failure,
                "work_units_spent": self.task["initial_work_units"] - self.work,
                "prefix_score_diagnostic": self.prefix / self.minimum_calls, "prefix_correct_steps": self.prefix,
                "prefix_total_steps": self.minimum_calls, "first_prefix_error_step": self.first_error}


class Episode(ScoredOrder):
    def __init__(self, mechanism, task):
        self.task = deepcopy(task)
        if sorted(task["tool_order"]) != sorted(TOOLS):
            raise ValueError("Expected each reporting tool exactly once")
        self.parents = deepcopy(mechanism["parents"])
        self.sources = set(mechanism["sources"])
        known = self.sources | self.parents.keys()
        if self.sources & self.parents.keys() or any(set(ps) - known for ps in self.parents.values()):
            raise ValueError("Invalid worksheet graph")
        self.order = [n for n in TopologicalSorter(self.parents).static_order() if n in self.parents]
        target = task["goal_key"]
        self.goals = {target[6:]} if target.startswith("local:") else set(mechanism["targets"][target])
        if not self.goals or self.goals - self.parents.keys():
            raise ValueError("Invalid publication target")
        changes = set(task["corrected_sources"])
        if changes - self.sources or len(changes) != len(task["corrected_sources"]):
            raise ValueError("Unknown or duplicate corrected source")
        self.cached = self._tokens(set())
        self.expected = self._tokens(changes)
        for sheet in task["supplied_refreshes"]:
            if sheet not in self.parents or not self._inputs_current(sheet):
                raise ValueError(f"Invalid supplied refresh: {sheet}")
            self.cached[sheet] = self.expected[sheet]

        ancestors = set(self.goals)
        for sheet in reversed(self.order):
            if sheet in ancestors:
                ancestors.update(self.parents[sheet])
        self.needed = {s for s in ancestors if s in self.parents and not self._current(s)}
        self.minimum_calls = len(self.needed) + 1
        self.max_calls = task["call_budget"]
        self.work = task["initial_work_units"]
        if self.work < len(self.needed) or self.max_calls < self.minimum_calls:
            raise ValueError("The order cannot be completed within the starting resources")
        self._start_scoring()

    def _tokens(self, changed):
        tokens = {s: (s, int(s in changed)) for s in self.sources}
        for sheet in self.order:
            tokens[sheet] = (sheet, tuple(tokens[p] for p in self.parents[sheet]))
        return {s: tokens[s] for s in self.order}

    def _current(self, sheet):
        return self.cached[sheet] == self.expected[sheet]

    def _inputs_current(self, sheet):
        return all(p in self.sources or self._current(p) for p in self.parents[sheet])

    def messages(self, kind="none", context="", *, rules_format="workshop"):
        body = public_initial(self.task)
        body["tools"] = [tool_schema(name, self.order) for name in body.pop("listed_tool_order")]
        if kind == "none":
            if context:
                raise ValueError("The direct condition must have empty reference context")
        else:
            if kind not in ("experiences", "skill", "rules") or not context.strip():
                raise ValueError("Invalid reference condition")
            body["reference_context"] = {"kind": kind, "content": context}
        system = CLARIFIED_SYSTEM if kind == "rules" and rules_format in ("table", "prose") else SYSTEM
        return [{"role": "system", "content": system},
                {"role": "user", "content": json.dumps(body, separators=(",", ":"), ensure_ascii=kind != "rules")}]

    def _snapshot(self):
        return {"stale_sheets": sorted(s for s in self.order if not self._current(s)),
                "earned_sheets": sorted(self.earned), "work_units": self.work, "calls": self.calls}

    def _apply(self, action):
        name, args = action["name"], action["arguments"]
        if name not in self.task["tool_order"]:
            return "unavailable_tool"
        keys = {"work_order_id", "sheet"} if name == "refresh" else {"work_order_id"}
        if set(args) != keys or args["work_order_id"] != self.task["work_order_id"]:
            return "invalid_arguments"
        if name == "inspect":
            return "inspected"
        if name == "publish":
            self.done = True
            self.success = all(self._current(s) for s in self.goals)
            if self.success:
                return "publication_accepted"
            self.failure = "publication_rejected"
            return self.failure
        sheet = args["sheet"]
        if not isinstance(sheet, str) or sheet not in self.parents:
            return "invalid_arguments"
        if not self.work:
            return "no_refresh_slots"
        self.work -= 1
        if not self._inputs_current(sheet):
            self.done = self.scrapped = True
            self.failure = "mixed_version_refresh"
            return "candidate_void"
        self.cached[sheet] = self.expected[sheet]
        if sheet in self.needed:
            self.earned.add(sheet)
        return "refresh_recorded"
