"""Read existing episode, instance or suite layouts without copying their data."""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path

if __package__:
    from .io_utils import read_json
else:
    from io_utils import read_json


TEST_SPLITS = ('test12', 'test30')


def has_questions(root):
    return (root / 'public/questions.jsonl').is_file()


def instance_names(data):
    """Discover instances from public inputs, without opening author files."""
    root = Path(data)
    instances = root / 'instances'
    if instances.is_dir():
        return sorted(p.name for p in instances.iterdir() if p.is_dir() and (
            any(has_questions(p / split) for split in TEST_SPLITS)
            or (p / 'public/mailbox.json').is_file()))
    if ((root / 'public/mailbox.json').is_file()
            or has_questions(root)
            or any(has_questions(root / split) for split in TEST_SPLITS)):
        return [root.name]
    raise ValueError('no supported mail dataset found: ' + str(root))


class MailDataset:
    """A data view; M01 and every other instance follow the same loading path.

    Public messages and private labels are deliberately loaded by separate
    methods. No policy is inferred from an instance name or directory order.
    """
    def __init__(self, data, *, instance=None, split=None):
        root = Path(data)
        if split is not None and split not in (*TEST_SPLITS, 'training20'):
            raise ValueError('split must be test12, test30 or training20')
        if (root / 'instances').is_dir():
            if instance not in instance_names(root):
                raise ValueError('select a known instance explicitly')
            root = root / 'instances' / instance
        elif instance is not None and instance != root.name:
            raise ValueError('unknown instance: ' + str(instance))
        self.instance_root = root
        if not (root / 'public/mailbox.json').is_file():
            splits = TEST_SPLITS if split is None else (split,)
            root = next((root / name for name in splits if has_questions(root / name)), root)
        self.root = root
        mailbox, questions = root / 'public/mailbox.json', root / 'public/questions.jsonl'
        if mailbox.is_file():
            self.public_path = mailbox
            self.format = 'mailbox'
            self.answer_path = root / 'designer/answer_key.json'
        elif questions.is_file():
            self.public_path = questions
            self.format = 'questions'
            self.answer_path = root / 'author/answer_key.json'
        else:
            raise ValueError('no public mailbox or questions: ' + str(root))

    def questions(self):
        return [json.loads(line) for line in self.public_path.read_text(
            encoding="utf-8-sig").splitlines() if line.strip()]

    def messages(self, case=None):
        if self.format == 'mailbox':
            rows = read_json(self.public_path)['messages']
        else:
            rows = []
            for question in self.questions():
                email = question['initial_observation']['email']
                if question['id'] != email['id']:
                    raise ValueError('question and email IDs differ')
                rows.append(email)
        if case is not None:
            rows = [row for row in rows if row['id'] == case]
            if len(rows) != 1:
                raise ValueError('unknown or duplicate email ID: ' + str(case))
        return copy.deepcopy(rows)

    def expected(self):
        value = read_json(self.answer_path)
        if self.format == 'mailbox':
            return value['expected_priorities']
        rows = value['answers']
        result = {row['id']: row['correct_label'] for row in rows}
        if len(result) != len(rows):
            raise ValueError('duplicate reference email ID')
        return result

    def public_sha256(self):
        return hashlib.sha256(self.public_path.read_bytes()).hexdigest()

    def policy(self):
        """Author-side ordered rules, used for construction/audits, not prompts."""
        if self.format == 'mailbox':
            return read_json(self.root / 'designer/policy.json')
        path = self.instance_root / 'author/policy.json'
        if not path.is_file() and self.instance_root.name in (*TEST_SPLITS, 'training20'):
            path = self.instance_root.parent / 'author/policy.json'
        return read_json(path)
