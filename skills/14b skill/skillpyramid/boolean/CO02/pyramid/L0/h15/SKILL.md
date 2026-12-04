---
name: CO-co02-h15
description: |
  **Skill:**
---

**Skill:**  
If a file path starts with `sdk/tests/` (condition **b**) and does **not** have `payments` as the immediate subdirectory under `sdk/src/` or `sdk/tests/` (violating condition **a**), then **@example/payments** is incorrect. The presence of `v2` (condition **d**) in the path suggests the file may relate to SDK tooling or version-specific tests, but this requires further validation.  

**Supporting Trajectory ID:** H15  
**Unresolved Alternatives:**  
- Could `v2` in the path imply `@example/core`?  
- Does `test_dispatch_codec.py` (condition **f**) indicate `@example/quality`?  

**Instance-Specific Guidance:**  
Prioritize condition **a** (check for `payments` directory) first. If false, evaluate `sdk/tests/` (condition **b**) and consider team labels like `@example/sdk-tooling` or `@example/quality` based on contextual clues (e.g., `v2`, test files). Avoid assuming `@example/payments` unless the path strictly matches condition **a**.
