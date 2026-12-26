---
name: CO-co04-h03
description: |
  Provisional Skill for Path-to-Team Mapping
---

### Provisional Skill for Path-to-Team Mapping

**Observation:**  
When a file path starts with `sdk/tests/` (i.e., **condition b** is true), the correct team is `@example/quality`. This is confirmed by trajectory **H03**, where the path `sdk/tests/orders/v2/generated/models/dispatch.test.ts` was correctly labeled as `@example/quality`.

**Rule Established:**  
- **If the path starts with `sdk/tests/`**, assign to `@example/quality`.  
- This takes precedence over other conditions (e.g., presence of `generated`, `v2`, or `models` directories) because condition b is evaluated **first** in the ordered sequence.

**Unresolved Alternatives:**  
- It is **not yet confirmed** how paths that satisfy **multiple conditions** (e.g., `sdk/tests/payments/...` or `sdk/src/payments/...` with `generated` directories) are resolved.  
- The mapping of **conditions a, c, d, e** to labels (e.g., `@example/payments`, `@example/sdk-tooling`) remains untested in this example.  

**Instance-Specific Guidance:**  
- Prioritize **condition b** (path starts with `sdk/tests/`) as the first check.  
- If false, proceed to check **condition a** (directory after `sdk/src/` or `sdk/tests/` is `payments`).  
- If neither applies, check for **any occurrence of `generated`, `v2`, or `models`** in the path (conditions c, d, e).  
- Default to `@example/core` if none apply.  

**Cited Trajectory:**  
- **H03** confirms the mapping of condition b → `@example/quality`.
