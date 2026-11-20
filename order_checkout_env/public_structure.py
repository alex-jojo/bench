"""Information shared by every checkout condition, independent of the store."""

PUBLIC_STRUCTURE = """Shared checkout structure
The six Boolean facts are a = no prior completed order, b = member, c = ordered through the app, d = merchandise subtotal before discounts and excluding shipping is at least CNY 200, e = includes a store-brand item, and f = ordered on Saturday or Sunday.
For membership_status, "Member" means b is true and "Regular customer" means b is false.
Every store has three ordered conditions and a default. Apply the first true condition. If none is true, use the default. The four branches map to four distinct listed promotions.
Each fact occurs exactly once across the three conditions. A condition is a single positive fact, or two or three positive facts joined by AND or by OR. The conditions, their order, and the assignment of promotions depend on the store.
When historical feedback is provided, true confirms the submitted promotion for that order. False rules out only that submission for that order."""

def with_public_structure(messages):
    """Preserve the caller's input, including user-only upstream prompts."""
    if messages and messages[0]["role"] == "system":
        first, *rest = messages
        if PUBLIC_STRUCTURE in first["content"]:
            return messages
        return [{**first, "content": first["content"] + "\n\n" + PUBLIC_STRUCTURE}, *rest]
    return [{"role": "system", "content": PUBLIC_STRUCTURE}, *messages]
