---
name: CO-co06-h14
description: |
  **Skill:**
---

**Skill:**  
When a path contains directories named `v2` or `models` **and** ends with `.py`, assign to `@example/quality`. This was confirmed by trajectory H14, where `sdk/src/payments/v2/custom/models/refund.py` (containing `v2`, `models`, and `.py`) was correctly labeled `@example/quality`.  

**Unresolved Alternatives:**  
- The rule might also apply to paths in `sdk/tests/` (condition b), but no such example exists in the feedback.  
- The presence of `generated` (condition c) may influence the label, but it was not present in H14.  
- The default `@example/core` remains untested in this instance.  

**Instance-Specific Guidance:**  
Prioritize checking for `v2`/`models` + `.py` (condition 2) before falling back to `@example/payments` (condition a).
