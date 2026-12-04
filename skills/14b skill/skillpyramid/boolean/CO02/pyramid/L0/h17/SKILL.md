---
name: CO-co02-h17
description: |
  Provisional Skill
---

### Provisional Skill

**If the filename ends with `.py` (condition f), assign to `@example/core` unless the path starts with `sdk/tests/` (condition b) or contains `generated`, `v2`, or `models` (conditions c, d, e).**  

**Observation from H17:**  
- Path: `sdk/src/payments/v2/custom/models/refund.py`  
- Condition **f** is true (`.py` filename).  
- Earlier conditions (b, c/d/e) are false (not in `sdk/tests/`, no `generated` directory).  
- Default is `@example/core`.  

**Unresolved Alternatives:**  
- Could a deeper directory (e.g., `models`) override `.py`? Not in this case, as conditions are evaluated in order (b → c/d/e → f).  
- Why isn’t `payments` (condition a) prioritized? It appears **a** is not part of the three conditions in this instance.  

**Instance-Specific Guidance:**  
- Prioritize `sdk/tests/` (quality) > `generated`/`v2`/`models` (tooling) > `.py` (core).  
- Default to `@example/core` if none apply.
