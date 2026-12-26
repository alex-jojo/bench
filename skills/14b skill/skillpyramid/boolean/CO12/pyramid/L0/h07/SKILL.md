---
name: CO-co12-h07
description: |
  Provisional Skill for This Instance
---

### Provisional Skill for This Instance

**Observation:**  
If the path starts with `sdk/tests/payments/` (satisfying condition **a**), the correct label is `@example/payments`. This is confirmed by trajectory **H07**, where the path `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts` was correctly labeled as `@example/payments`.

**Rule:**  
- **Condition a** (directory immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.  
- **Untested possibilities:** Whether other conditions (e.g., `generated`, `v2`, or `models` directories) override this rule are not confirmed by this trajectory.  
- **Evidence rules out:** No other label (e.g., `@example/quality`, `@example/sdk-tooling`) is supported for this pattern.  

**Future Guidance:**  
- For paths starting with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments`.  
- If a path matches **a** and **b** (e.g., `sdk/tests/payments/...`), prioritize **a** as the first condition.  
- Unresolved: Whether deeper directories (e.g., `generated`, `v2`) affect this rule in other cases.  

**Supporting Trajectory:**  
- **H07** confirms the rule for `sdk/tests/payments/...`.
