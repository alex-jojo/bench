---
name: CO-co11-h01
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a file path starts with `sdk/src/payments` (satisfying condition **a**), the correct team label is `@example/payments`, even if other conditions like `v2` (condition **d**) are present. The initial submission of `@example/sdk-tooling` was incorrect because condition **a** takes precedence over other conditions.

**Rule:**  
If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign `@example/payments`. This overrides other conditions (e.g., `v2` or `generated`) unless explicitly specified otherwise in the task structure.

**Unresolved Alternatives:**  
- The exact order of conditions (e.g., whether **a** is evaluated before **d**) is critical but not explicitly defined in the task.  
- Other conditions (e.g., `models` or `generated`) may have different team mappings not tested here.  

**Example Trajectory ID:** H01
