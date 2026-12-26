---
name: CO-co06-h06
description: |
  **Provisional Skill for Instance-Specific Labeling**
---

**Provisional Skill for Instance-Specific Labeling**  
When the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is **`@example/payments`**, regardless of deeper directories like `v2`, `generated`, or `models`. This takes precedence over other conditions (e.g., `generated` or `tests` in the path).  

**Evidence from Trajectory H06**:  
- Path: `sdk/tests/payments/v2/generated/codecs/refund_codec.test.ts`  
- Condition **a** is true: The directory immediately after `sdk/tests/` is `payments`.  
- The submitted label `@example/quality` was incorrect because **a** (not **b** or **c/d/e**) determines the team.  

**Unresolved Alternatives**:  
- If a path starts with `sdk/src/` or `sdk/tests/` but **not** `payments`, other conditions (e.g., `generated`, `v2`, or `models`) might apply.  
- No evidence yet confirms how `sdk/src/` vs. `sdk/tests/` affects team assignment beyond `payments`.  

**Future Guidance**:  
Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Use `@example/payments` for such paths. Avoid assuming `tests` implies `@example/quality` without checking earlier conditions.
