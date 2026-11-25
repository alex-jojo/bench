"""English public materials for the three early P01 datasets."""
import json
from pathlib import Path
import re


INSTRUCTION = """# One-step state prediction

Cells with the same glyph share an update rule. Learn these rules from the recorded attempts.
The same action can have different effects in different states.
You are given the entire current board and one button. Predict the entire board after clicking that button once.
All cell changes result from that one click. A changed cell does not trigger another click.
There is no goal board or exploration interface in this test, and you do not need to find a sequence of actions.

Read the cells from left to right and top to bottom in A B C D E F G H I order.
Submit one JSON object with a next_state string of nine 0/1 digits, for example {"next_state":"000000000"}.
Use only the next_state field. Each question has one independent submission.
Submitting ends the question without revealing the correct answer or whether your prediction was correct.
"""

PROTOCOL = ("Buttons with the same glyph share an unknown update rule. After a click, observe the board "
            "and the remaining click budget. At submission the terminal reward is 1 if the entire board matches "
            "the goal, and 0 otherwise. There are at most 10 clicks. Exhausting the budget triggers an automatic "
            "goal check. There is no intermediate reward.")

TRAINING_README = """# Fixed training materials

The learner pack and its Markdown trajectories describe the same P01 coverage_revision attempts in English.
The 20 synthetic attempts replay manually specified strategies in a deterministic environment. Generating them required no model calls.
Across the 132 clicks, 12 attempts succeeded and 8 ended with an incorrect early submission. None of those eight exhausted the budget.
The initial board (000000000), goal (111010001), glyph layout and update rules are the same in every attempt. Rewards are terminal only.
The training material is supplied as one fixed collection. The experimental condition determines how it is used to generate a skill.
Preparing the dataset and interface required no skill extraction or model inference.
"""

HAN = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]")


def require_english(messages):
    for message in messages:
        if message["role"] not in ("system", "user", "tool"):
            continue
        text = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), message["content"])
        text = re.sub(r"([\ud800-\udbff])([\udc00-\udfff])",
                      lambda m: chr(0x10000 + ((ord(m[1]) - 0xd800) << 10) + ord(m[2]) - 0xdc00), text)
        if HAN.search(text):
            raise ValueError(f"The {message['role']} message contains untranslated text. Use the English edition of the supplied material.")


def english_trajectories(text):
    translations = {
        "# P01：条件联动的20条完整轨迹": "# P01: 20 complete trajectories with conditional interactions",
        "所有尝试共用同一初态、目标、符号布局和隐藏机制。编号只是索引，公开JSON已混排。":
            "All attempts share the same initial board, goal, glyph layout and hidden rules. IDs are indices only. The public JSON uses shuffled order.",
        "状态按ABCDEFGHI展开。初态：000000000；目标：111010001；每次最多10次点击。每条下列路径最后都提交，再给终局R；中间没有过程reward。":
            "Read the board in ABCDEFGHI order. The initial board is 000000000 and the goal is 111010001. Each attempt allows up to 10 clicks. Each trajectory below ends with submission and a terminal reward R. There is no intermediate reward.",
        "：成功，R=": ": success, R=",
        "：失败，R=": ": failure, R=",
        "提交；R=": "submit; R=",
    }
    for old, new in translations.items():
        text = text.replace(old, new)
    if re.search(r"[\u3400-\u9fff]", text):
        raise ValueError("unknown text in the legacy P01 trajectory Markdown")
    return text


def write_english_dataset(data):
    from .mechanism import LEGACY_ENGLISH_RULES, board

    rule_file = Path(data) / "private/true_rules.json"
    rules = json.loads(rule_file.read_bytes())
    original = {"g1": "翻转自身，其余不变。", "g2": "翻转自身；若自身操作前为1，再翻转右邻。",
                "g3": "翻转自身；若自身操作前为1，再翻转左邻。"}
    if rules["rules"] not in (original, LEGACY_ENGLISH_RULES):
        raise ValueError("unexpected legacy P01 rules")
    rules["rules"] = LEGACY_ENGLISH_RULES
    rules["boundary"] = "Ignore neighbors outside the board. Do not cross rows, wrap, or trigger chained clicks."
    rules["update"] = "All conditions read the board before the click. Updates are independent of the goal, history, and click count."
    rule_file.write_bytes((json.dumps(rules, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    public = Path(data) / "public"
    training = public / "training"
    test = public / "test"
    pack_path = training / "learner_pack.json"
    pack = json.loads(pack_path.read_bytes())
    pack["public_protocol"] = PROTOCOL
    pack_path.write_bytes((json.dumps(pack, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    trace_file = training / "TRAJECTORIES_20.md"
    trace_file.write_bytes(english_trajectories(trace_file.read_text(encoding="utf-8")).encode("utf-8"))
    (training / "README.md").write_bytes(TRAINING_README.encode("utf-8"))
    (test / "instruction.md").write_bytes(INSTRUCTION.encode("utf-8"))
    questions = [json.loads(line) for line in (test / "questions.jsonl").read_bytes().splitlines()]
    layout = json.loads((public / "layout.json").read_bytes())
    tiles = [f"{tile['button']}[{tile['glyph']}]" for tile in layout["tiles"]]
    lines = [f"# P01: {len(questions)} one-step prediction questions", "", INSTRUCTION,
             "```text", *[" ".join(tiles[n:n + 3]) for n in (0, 3, 6)], "```", ""]
    for question in questions:
        lines.extend([f"## {question['id']}: Click {question['button']}", "", "```text", board(question["before"]), "```", ""])
    (test / f"QUESTIONS_{len(questions)}.md").write_bytes("\n".join(lines).encode("utf-8"))
