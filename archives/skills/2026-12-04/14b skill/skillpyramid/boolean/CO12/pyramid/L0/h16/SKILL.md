---
name: CO-co12-h16
description: |
  Skill:
---

### Skill:  
**If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, assign `@example/payments` regardless of other directory components (e.g., `models`, `v1`, etc.).**

**Evidence from trajectory H16:**  
- Path: `sdk/src/payments/v1/custom/models/refund.ts`  
- Condition **a** is satisfied (directory after `sdk/src/` is `payments`).  
- Condition **b** (starts with `sdk/tests/`) is false.  
- Conditions **c**, **d**, **e** (generated, v2, models) are **not** the first true condition.  
- The correct label is `@example/payments`, not `@example/sdk-tooling`.  

**Unresolved alternatives:**  
- No evidence rules out `@example/core` as a default, but condition **a** takes precedence.  
- Paths with `models` or `v2` may trigger other conditions if **a** is false.  

**Future guidance:**  
- Always prioritize **a** (payments module) over other directory components.  
- Only consider `generated`, `v2`, or `models` if **a** is false.
