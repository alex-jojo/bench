"""Public puzzle inputs and explicitly separate author-side files."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

from state_transition_protocol import STATE_DEPENDENCE_HINT, prediction_question


CLICK_VALUE_GUIDE = (
    "Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, "
    "clicking a 0 can affect neighboring cells differently from clicking a 1."
)


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def _is_instance(root):
    return (root / 'public/layout.json').is_file() and (root / 'public/test/questions.jsonl').is_file()


def _data_root(data):
    root = Path(data)
    return root / 'data' if (root / 'data').is_dir() and not _is_instance(root) else root


def instance_names(data):
    """Instance discovery only inspects public paths/layouts."""
    root = _data_root(data)
    if _is_instance(root):
        return [read_json(root / 'public/layout.json')['instance_id']]
    return sorted(p.name for p in root.iterdir() if p.is_dir() and _is_instance(p))


class PuzzleDataset:
    def __init__(self, data, *, instance=None):
        root = _data_root(data)
        if _is_instance(root):
            if instance is not None and instance not in instance_names(root):
                raise ValueError('unknown puzzle instance')
        else:
            if instance is None or instance not in instance_names(root):
                raise ValueError('select a known puzzle instance explicitly')
            root = root / instance
        self.root = root

    def questions(self):
        path = self.root / 'public/test/questions.jsonl'
        lines = path.read_text(encoding='utf-8').splitlines()
        return [prediction_question(json.loads(line), 'button') for line in lines if line.strip()]

    def layout(self):
        return read_json(self.root / 'public/layout.json')

    def instruction(self):
        raw = (self.root / 'public/test/instruction.md').read_bytes()
        if hashlib.sha256(raw).hexdigest() == '096dbfe565c8e9cfa7db10bbba541b53e42e5da193ff4b041f9a6b2f79be6c83':
            from .legacy_english import INSTRUCTION
            return INSTRUCTION.replace(STATE_DEPENDENCE_HINT, CLICK_VALUE_GUIDE)
        # Older suites include the explicit rule-selection hint in their public instructions.
        text = raw.decode('utf-8').replace(STATE_DEPENDENCE_HINT, CLICK_VALUE_GUIDE)
        if CLICK_VALUE_GUIDE not in text:
            text = CLICK_VALUE_GUIDE + "\n" + text
        for old in ("You may include an optional string reason.", "An optional string reason is allowed."):
            text = text.replace(old, "Use only the next_state field.")
        return text

    def training(self):
        raw = (self.root / 'public/training/learner_pack.json').read_bytes()
        pack = json.loads(raw)
        if hashlib.sha256(raw).hexdigest() == '2eafdeea28e6b2a282e615766c284e4d306bacc80255f31767b38cfe6b8013b8':
            from .legacy_english import PROTOCOL
            pack["public_protocol"] = PROTOCOL
        return pack

    def answers(self):
        """Author-side grading only; sessions and prompts never call this."""
        return read_json(self.root / 'private/answers.json')

    def author_config(self):
        return read_json(self.root / 'private/author_config.json')
