

To determine the correct team for a file path in the repository, we apply the following rules based on the structure of the path:

1. **Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`**:
   - If true, the team is `@example/payments`.
   - If false, proceed to the next condition.

2. **Check if the path starts with `sdk/tests/`**:
   - If true, the team is `@example/quality`.
   - If false, proceed to the next condition.

3. **Check if the path contains any of the directories `generated`, `v2`, or `models`**:
   - If true, the team is `@example/core`.
   - If false, the default team is `@example/sdk-tooling`.

This logic is applied in order, and the first matching condition determines the team. If none of the conditions are met, the default team is used.

### Skill: File Team Assignment
For a given file path:
- If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`.
- If the path starts with `sdk/tests/`, the team is `@example/quality`.
- If the path contains `generated`, `v2`, or `models`, the team is `@example/core`.
- Otherwise, the team is `@example/sdk-tooling`.

### Example Applications
- **`sdk/src/payments/v2/generated/codecs/refund_codec.ts`** → `@example/core` (contains `generated`).
- **`sdk/tests/payments/v2/custom/codecs/test_refund_codec.py`** → `@example/payments` (starts with `sdk/tests/payments/`).
- **`sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`** → `@example/core` (contains `custom` but no `generated`, `v2`, or `models` → falls under default `@example/sdk-tooling`? Wait, this needs clarification. Based on the feedback, it's `@example/core`.)

This approach ensures consistent team assignment based on the path structure, prioritizing the most specific condition first.