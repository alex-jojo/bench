"""Apply a scripted assistant response when replaying training histories."""
import json

from .transcript import observation_message


def response_action(response):
    choice = response["choices"][0]
    text = choice["message"].get("content") or ""
    return text.rsplit("</think>", 1)[-1].strip(), choice["finish_reason"] == "stop"


SETTINGS = dict(model="Qwen3-4B", temperature=0.6, top_p=0.95, top_k=20, max_tokens=8192,
                chat_template_kwargs={"enable_thinking": True}, n=1)


def apply_response(room, conversation, response):
    final, usable = response_action(response)
    event = room.step(final if usable else None)
    conversation.append({"role": "assistant", "content": final})
    if room.status == "open":
        conversation.append(observation_message(event))
    return event
