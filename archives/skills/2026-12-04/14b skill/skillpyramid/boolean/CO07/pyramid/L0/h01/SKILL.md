---
name: CO-co07-h01
description: |
  Skill:
---

### Skill:  
**If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the team is `@example/payments` regardless of other directory components like `generated`, `models`, or `v2`.**  

**Supporting Trajectory ID:** H01  
- The path `sdk/src/payments/v1/generated/models/refund.py` satisfies condition **a** (immediate directory after `sdk/src/` is `payments`).  
- Even though the path includes `generated` (c) and `models` (e), **condition a takes precedence** in the ordered evaluation.  
- The incorrect submission of `@example/quality` highlights that deeper directories or file types (e.g., `.py`) do not override condition a.  

**Unresolved Alternatives:**  
- No evidence yet confirms whether `generated`/`models` directories in non-`payments` paths (e.g., `sdk/src/core/models/`) would map to a different team.  
- The role of `v2` (d) or `tests` (b) in other contexts remains untested.  

**Future Guidance:**  
- Prioritize **condition a** (payment module) when `payments` is the immediate subdirectory of `sdk/src/` or `sdk/tests/`.  
- Only evaluate other conditions (e.g., `generated`, `models`) if condition a is **not** met.
