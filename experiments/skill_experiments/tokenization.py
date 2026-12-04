"""Shared token counting, independent of any environment adapter."""

def input_tokens(tokenizer, messages, *, enable_thinking=True):
    # Transformers versions may return either IDs or a BatchEncoding mapping.
    encoded = tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                            enable_thinking=enable_thinking, return_dict=False)
    if hasattr(encoded, "keys"):
        encoded = encoded["input_ids"]
    if encoded and isinstance(encoded[0], list):
        raise ValueError("expected one unbatched request")
    return len(encoded)
