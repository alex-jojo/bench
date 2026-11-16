"""Refuse Chinese model inputs in this edition, including escaped JSON text."""
import re

_HAN = re.compile(r'[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0002fa1f]')
_ESCAPE = re.compile(r'\\u([0-9a-fA-F]{4})')
_PAIR = re.compile(r'\\u([dD][89aAbB][0-9a-fA-F]{2})\\u([dD][c-fC-F][0-9a-fA-F]{2})')
_INSTRUCTION = 'Write all skill content, examples, and explanations in English. Keep identifiers and JSON keys unchanged.'


def english_text(value):
    text = _PAIR.sub(lambda m:chr(0x10000+((int(m[1],16)-0xd800)<<10)+(int(m[2],16)-0xdc00)),value)
    if _HAN.search(_ESCAPE.sub(lambda m:chr(int(m[1],16)),text)):
        raise ValueError('Chinese text in an English benchmark input. Correct the English source before starting inference.')
    return value


def english_messages(messages, *, authoring=False):
    result = [dict(m, content=english_text(m['content'])) if m['role'] != 'assistant' else dict(m) for m in messages]
    if authoring:
        if not result or result[0]['role'] != 'system':
            result.insert(0, {'role':'system','content':_INSTRUCTION})
        elif _INSTRUCTION not in result[0]['content']:
            result[0]['content'] += '\n\n' + _INSTRUCTION
    return result
