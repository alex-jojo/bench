

To determine the correct team for a given file path, we apply the following rules in order:

1. **Check if the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`.**  
   - If true, the team is `@example/payments`.

2. **If not the above, check if the path starts with `sdk/tests/`.**  
   - If true, the team is `@example/quality`.

3. **If not the above, check if any directory component is `generated`, `v2`, or `models`.**  
   - If true, the team is `@example/sdk-tooling`.

4. **If none of the above, check if the filename ends with `.py`.**  
   - If true, the team is `@example/core`.

---

### Skill Induction

**Rule:**  
If a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments`. Otherwise, if the path starts with `sdk/tests/`, the team is `@example/quality`. If the path contains `generated`, `v2`, or `models`, the team is `@example/sdk-tooling`. If the filename ends with `.py`, the team is `@example/core`.

**Example:**  
- `sdk/src/payments/v2/generated/models/refund.py` → `@example/payments` (path starts with `sdk/src/payments/`).  
- `sdk/tests/payments/v2/custom/codecs/refund_codec.test.ts` → `@example/payments` (path starts with `sdk/tests/payments/`).  
- `sdk/tests/orders/v2/generated/models/dispatch.test.ts` → `@example/quality` (path starts with `sdk/tests/`).  
- `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` → `@example/sdk-tooling` (contains `generated`).  
- `sdk/tests/payments/v1/custom/models/test_refund.py` → `@example/payments` (path starts with `sdk/tests/payments/`).  

**Note:** The feedback for `H07` (path: `sdk/src/payments/v2/generated/models/refund.py`) is conflicting with the rule, but based on the path structure, the correct team should be `@example/payments`. This may indicate an error in the feedback or an edge case not covered by the rule.