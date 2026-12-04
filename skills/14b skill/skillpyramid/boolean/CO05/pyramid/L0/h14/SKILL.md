---
name: CO-co05-h14
description: |
  Provisional Skill
---

### Provisional Skill

**Observation:** When a file path contains any directory component named `generated`, `v2`, or `models` **and** ends with `.py`, the label is `@example/sdk-tooling`. This overrides other conditions like `payments` or `tests` directories.  

**Supporting Trajectory ID:** H14  
- Path: `sdk/src/payments/v1/custom/models/refund.py`  
  - Contains `models` (satisfies `e`) and ends with `.py` (satisfies `f`).  
  - Condition 1 (`(c OR d OR e) AND f`) is true, so `@example/sdk-tooling` is assigned.  

**Unresolved Alternatives:**  
- If a path satisfies `a` (e.g., `sdk/src/payments/...`) **without** `c`, `d`, or `e`, the fallback would be `@example/payments`.  
- Paths starting with `sdk/tests/` (satisfying `b`) would map to `@example/quality` unless overridden by `c`, `d`, or `e` + `.py`.  

**Instance-Specific Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` in any directory **and** `.py` extension first. Only if these fail, evaluate `a` or `b`.
