---
name: CO-co02-h14
description: |
  Provisional Skill for Path-to-Team Assignment
---

### Provisional Skill for Path-to-Team Assignment

**Observation:**  
When the path starts with `sdk/tests/`, the team is `@example/quality`. This is confirmed by the correct submission in **trajectory H14** (`sdk/tests/payments/v1/custom/codecs/test_refund_codec.py` → `@example/quality`).

**Rule:**  
If the path starts with `sdk/tests/` (condition **b**), assign `@example/quality`. This takes precedence over other conditions (e.g., presence of `payments`, `generated`, `v2`, or `models` directories). If none of the conditions apply, default to `@example/payments`.

**Unresolved Alternatives:**  
- It is unclear how `sdk/src/` paths are handled (e.g., whether they map to `@example/payments` or another team).  
- The role of `generated`, `v2`, or `models` directories in other contexts remains untested.  

**Instance-Specific Guidance:**  
Prioritize checking if the path starts with `sdk/tests/` first. If true, assign `@example/quality`. Otherwise, evaluate deeper directory components (e.g., `generated`, `v2`, `models`) and fall back to `@example/payments` if no conditions match.
