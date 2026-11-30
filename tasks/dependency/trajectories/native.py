"""Write and read scripted CPU episodes at the native runner's file boundaries."""
import json
from pathlib import PurePosixPath
from zipfile import ZIP_DEFLATED, ZipInfo


def layout_for(family):
    return {"workshop_revised": "workshop", "floor_plan": "ledger"}.get(family, family)


def write(z, name, obj):
    entry = ZipInfo(str(name))
    entry.create_system = 3
    entry.compress_type = ZIP_DEFLATED
    entry.external_attr = 0o100644 << 16
    z.writestr(entry, json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")


def read(z, name):
    return json.loads(z.read(str(name)))


def emit_case(z, family, world, ident, episode, opening, actions):
    family = layout_for(family)
    base = PurePosixPath(world, ident)
    history = list(opening)
    steps = []
    for n, action in enumerate(actions, 1):
        final = json.dumps({"action": action}, separators=(",", ":"))
        if family == "workshop":
            folder = base / "calls" / str(n)
            write(z, folder / "request.json", {"messages": history})
            transition = episode.step(final)
            receipt = transition["observation"]
            steps.append({"step": n, "call_folder": str(folder), "final": final, **transition})
        elif family == "ledger":
            write(z, base / f"request-{n:02}.json", history)
            transition = episode.step(final)
            receipt = transition["observation"]
            write(z, base / f"step-{n:02}.json", {
                "raw": None, "final": final, "usable": True, "finish": None,
                "prompt_tokens": None, "completion_tokens": None, "completion_ids": None,
                "transition": transition})
        else:
            write(z, base / f"request-{n}.json", {"messages": history})
            receipt = episode.step(final)
            steps.append({"model_action": final, "finish": None, "closed": None, "observation": receipt})
        feedback = episode.observation_message(receipt) if family in ("workshop", "ledger") else json.dumps(receipt)
        history.extend([{"role": "assistant", "content": final}, {"role": "user", "content": feedback}])
    if not actions or not episode.done:
        raise ValueError(f"Unfinished training work order: {base}")
    if family == "workshop":
        grade = episode.grade()
        write(z, base / "STEPS.json", steps)
        write(z, base / "RESULT.json", {"id": ident, "instance": world, "condition": "scripted_direct",
              "category": "training", "model_calls": 0, "format_errors": 0, **grade})
    elif family == "ledger":
        grade = episode.grade()
        write(z, base / "grade.json", grade)
    else:
        grade = episode.grade
        write(z, base / "turns.json", steps)
        write(z, base / "grade.json", {"condition": "scripted_direct", "case": ident,
                                      "calls": len(steps), **grade})
    return grade


def public_history(z, family, world, ident):
    """Whitelist actor-visible observations. Never feed evaluator diagnostics to the learner."""
    family = layout_for(family)
    base = PurePosixPath(world, ident)
    if family == "workshop":
        steps = read(z, base / "STEPS.json")
        messages = read(z, PurePosixPath(steps[0]["call_folder"]) / "request.json")["messages"]
        turns = [(json.loads(s["final"])["action"], s["observation"]) for s in steps]
    elif family == "ledger":
        messages = read(z, base / "request-01.json")
        turns = []
        n = 1
        while True:
            step = read(z, base / f"step-{n:02}.json")
            receipt = step["transition"]["observation"]
            turns.append((json.loads(step["final"])["action"], receipt))
            if receipt["work_order_ended"]:
                break
            n += 1
    else:
        messages = read(z, base / "request-1.json")["messages"]
        turns = [(json.loads(s["model_action"])["action"], s["observation"])
                 for s in read(z, base / "turns.json")]
    order = json.loads(messages[1]["content"])
    if "reference_context" in order:
        raise ValueError("Private reference in a training work order")
    return order, turns
