---
name: CO-co06-h16
description: |
  Skill: Payments Module Ownership
---

### Skill: Payments Module Ownership

**Observation**: When a file path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the immediate directory after `sdk/src/` or `sdk/tests/` is `payments`, satisfying **condition a**. This directly maps to the `@example/payments` team, regardless of deeper subdirectories (e.g., `/v1/custom/codecs/`) or file extensions (e.g., `.ts`). 

**Supporting Trajectory**: H16 confirms this rule, as the path `sdk/src/payments/v1/custom/codecs/refund_codec.ts` triggered condition a and was correctly labeled `@example/payments`.

**Unresolved Alternatives**:  
- If a file path includes `generated`, `v2`, or `models` at any depth (e.g., `sdk/src/payments/models/...`), these could override the team assignment under different conditions. However, in this case, such directories are absent.  
- The presence of `.py` files (condition f) or other directory structures might trigger different rules in other cases, but no evidence contradicts this rule here.

**Instance-Specific Guidance**:  
- Prioritize **condition a** when the path starts with `sdk/src/payments/` or `sdk/tests/payments/`.  
- Ignore deeper directories, file purposes, or extensions unless conditions c, d, e, or f explicitly apply.  
- Default to `@example/core` only if none of the conditions a–f are met.
