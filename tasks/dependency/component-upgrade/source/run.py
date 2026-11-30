"""Recorded sampling parameters for auditing historical transcripts."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

SETTINGS = dict(model="Qwen3-4B", temperature=0.6, top_p=0.95, top_k=20, stream=False,
                chat_template_kwargs={"enable_thinking": True}, max_tokens=4096)
