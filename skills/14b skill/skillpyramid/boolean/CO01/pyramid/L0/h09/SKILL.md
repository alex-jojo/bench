---
name: CO-co01-h09
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/tests/` (condition **b**), the team ownership is **@example/quality**. This is supported by trajectory **H09**, where the path `sdk/tests/orders/v2/generated/codecs/dispatch_codec.test.ts` was correctly labeled as `@example/quality`.

**Rule:**  
If the path starts with `sdk/tests/`, assign to **@example/quality**. This overrides other conditions (e.g., presence of `generated` or `v2`) because **b** is evaluated first in the ordered conditions.

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `generated` or `v2`) would override this rule in other cases.  
- No evidence yet links `generated` or `v2` to other teams (e.g., `@example/sdk-tooling` or `@example/core`).  

**Instance-Specific Guidance:**  
Prioritize condition **b** (paths starting with `sdk/tests/`) for quality team ownership. Do not assume other conditions (like `generated` or `v2`) influence the label unless explicitly tested.
