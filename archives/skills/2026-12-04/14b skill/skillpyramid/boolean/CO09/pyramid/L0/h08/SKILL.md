---
name: CO-co09-h08
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/tests/payments/` (condition **a** is true), the team is **@example/payments**, regardless of other directory components like `generated`, `v2`, or `models`. The presence of these directories does not override the module determined by the immediate `payments` directory.  

**Evidence:**  
- Trajectory H08: Path `sdk/tests/payments/v2/generated/models/test_refund.py` satisfies **a** (immediate `payments` after `sdk/tests/`). Despite `generated`, `v2`, and `models` (conditions **c**, **d**, **e**), the correct label is **@example/payments**, not **@example/quality**.  

**Unresolved Alternatives:**  
- The rules do not explicitly clarify how `generated`, `v2`, or `models` interact with **a**. However, the task definition explicitly states that **a** determines the module **alone**, ignoring later directories.  

**Instance-Specific Guidance:**  
Prioritize **a** (immediate `payments` directory) over other conditions. Labels like `@example/quality` are incorrect for test files in `sdk/tests/payments/`.
