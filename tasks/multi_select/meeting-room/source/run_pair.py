"""Replay recorded room actions for training-history validation."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

import json
from experiments.process_rewards import response_action

SETTINGS = dict(model="Qwen3-4B", temperature=0.6, top_p=0.95, top_k=20, max_tokens=4096,
                chat_template_kwargs={"enable_thinking": True}, n=1)


def apply_response(room, conversation, response):
    final, usable = response_action(response)
    event = room.step(final if usable else None)
    conversation.extend([{"role": "assistant", "content": final},
                         {"role": "user", "content": "Observation\n" + json.dumps(event)}])
    return event
