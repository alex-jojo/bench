---
name: CO-co02-h03
description: |
  Skill for Path-Based Team Assignment
---

### Skill for Path-Based Team Assignment

**Observation:**  
When a file path starts with `sdk/tests/` **and** contains the directory `generated` or `models` (at any depth), the correct team label is **`@example/payments`**. This is confirmed by the submission in **H03**, where the path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` matched these conditions and was correctly labeled `@example/payments`.

**Rule:**  
If the path starts with `sdk/tests/` **AND** contains either `generated` or `models` (any depth), assign **`@example/payments`**.

**Unresolved Alternatives:**  
- The exact structure of the three ordered conditions is not fully specified, but this rule aligns with the feedback.  
- Other combinations (e.g., `sdk/src/` with `payments`, or `v2` with `.py`) may map to different labels but are not tested here.  

**Future Guidance:**  
For paths in `sdk/tests/` with `generated` or `models`, prioritize `@example/payments`. For other cases, further conditions (e.g., `v2`, `models`, or `.py`) may override this rule.
