

To determine the correct team for each file path based on the provided rules and feedback, we analyze the path components and apply the conditions in order. The three conditions and the default are evaluated in sequence, and the first true condition determines the team. If none of the three conditions are met, the default applies.

### Key Rules:
1. **Condition A**: If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, then the team is `@example/payments`.
2. **Condition B**: If the path starts with `sdk/tests/`, then the team is `@example/core`.
3. **Condition C**: If any of the directories `generated`, `v2`, or `models` appear in the path, the team is `@example/quality`.
4. **Default (Condition D)**: If none of the above, and the filename ends with `.py`, the team is `@example/sdk-tooling`.

### Skill Induction:
The correct team assignment depends on the first applicable condition in the order of A → B → C → D. Files under `payments` (Condition A) or in `sdk/tests/` (Condition B) are prioritized. If none of these apply, the presence of `generated`, `v2`, or `models` (Condition C) determines the team as `quality`, and the default applies if the filename ends with `.py`.

### Example Analysis:
- **H05**: Path `sdk/src/orders/v2/custom/codecs/dispatch_codec.py` → No `payments` or `tests`, but `v2` is present → Team is `@example/quality`.
- **H14**: Path `sdk/src/payments/v2/custom/models/refund.py` → `payments` is in the directory → Team is `@example/payments`.

### Final Answer:
The correct team for the path `sdk/src/payments/v2/custom/models/refund.py` is `@example/payments` based on the presence of `payments` in the directory.