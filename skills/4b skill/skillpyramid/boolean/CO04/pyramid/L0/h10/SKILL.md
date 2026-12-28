---
name: CO-co04-h10
description: |
  The file path `sdk/tests/payments/v1/custom/models/test_refund.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. This is confirmed by the correct feedback.
---

The file path `sdk/tests/payments/v1/custom/models/test_refund.py` satisfies **condition a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. This is confirmed by the correct feedback. 

**Skill:**  
If a file path starts with `sdk/tests/` and the next directory is `payments`, the team is `@example/payments`.  
**Unresolved Alternative:**  
If the path contains `models` (condition e) or `v2` (condition d), but not `payments` after `sdk/tests/`, the team might be `@example/core` or `@example/quality` (untested).  

**Instance Guidance:**  
Prioritize condition a over other rules (e.g., `models`, `v2`). Always check `payments` immediately after `sdk/tests/` first.
