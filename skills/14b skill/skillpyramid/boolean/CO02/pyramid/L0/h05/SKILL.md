---
name: CO-co02-h05
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**  
If a path contains both `v2` and `models` directory components **and** ends with `.py`, label as `@example/payments`.  

**Evidence from Trajectory H05**:  
- Path: `sdk/src/orders/v2/custom/models/dispatch.py`  
  - Contains `v2` and `models` (satisfies both conditions).  
  - Filename ends with `.py` (matches `f`).  
  - Feedback confirms `@example/payments` as correct.  

**Unresolved Alternatives**:  
- No evidence yet rules out other team labels for paths with `v2`/`models` + `.py`.  
- Need more examples to determine if this pattern is exclusive to `@example/payments`.  

**Instance-Specific Guidance**:  
- Prioritize paths with `v2` and `models` + `.py` for `@example/payments`.  
- Default to `@example/core` unless other conditions (e.g., `a`, `b`) are explicitly met.
