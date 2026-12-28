---
name: CO-co04-h20
description: |
  The correct team for the file path `sdk/src/payments/v1/custom/models/refund.py` is determined by condition **a**, which checks if the directory immediately after `sdk/src/` is `payments`. Since the path starts with `sdk/src/payments/`, this condition is satisfied, and the team is `@example/payments`.
---

The correct team for the file path `sdk/src/payments/v1/custom/models/refund.py` is determined by condition **a**, which checks if the directory immediately after `sdk/src/` is `payments`. Since the path starts with `sdk/src/payments/`, this condition is satisfied, and the team is `@example/payments`.

**Skill Induction:**  
The path's directory structure under `sdk/src/payments/` (immediately after `sdk/src/`) directly maps to the `@example/payments` team. This rule holds when the immediate parent directory of the file is `payments` under `sdk/src/`, regardless of deeper subdirectories or filenames.  

**Unresolved Alternatives:**  
- If the path had `sdk/tests/payments/` (condition **b**), the team would be `@example/quality` (as per the default in the problem's structure).  
- If the path contained `generated/` (condition **c**) or `v2/` (condition **d**), the team would shift to `@example/sdk-tooling` or `@example/core`, respectively.  
- The filename ending in `.py` (condition **f**) does not override condition **a** in this case.  

**Instance-Specific Guidance:**  
Prioritize condition **a** first. If the path starts with `sdk/src/payments/`, the team is `@example/payments`. Otherwise, evaluate subsequent conditions (e.g., `sdk/tests/`, `generated/`, `v2/`, `models/`).  

**Skill (Markdown):**  
```markdown  
If the file path starts with `sdk/src/payments/`, assign to `@example/payments`. Otherwise, check for `sdk/tests/` (quality), `generated/` (sdk-tooling), `v2/` (core), or `models/` (core) in order.  
```
