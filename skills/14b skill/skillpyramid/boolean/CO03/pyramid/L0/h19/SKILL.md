---
name: CO-co03-h19
description: |
  Provisional Skill for File Ownership Assignment
---

### Provisional Skill for File Ownership Assignment

**Observation:**  
If a file's path includes the directory component `generated` (condition c), it is owned by the `@example/sdk-tooling` team. This is supported by trajectory **H19**, where the path `sdk/tests/payments/v2/generated/codecs/test_refund_codec.py` included `generated` and was correctly labeled `@example/sdk-tooling`.

**Key Inference:**  
The presence of `generated` in the path (at any depth) takes precedence over other conditions (e.g., `sdk/tests/` or `payments` directories) for team assignment. This suggests that files in `generated` directories are explicitly managed by the tooling team, regardless of their location within the SDK structure.

**Unresolved Alternatives:**  
- It is unclear whether other conditions (e.g., `v2`, `models`, or `sdk/tests/`) might override `generated` in specific cases.  
- No evidence yet confirms whether `generated` directories outside `sdk/` (e.g., in `core/`) would follow the same rule.  

**Guidance for Future Cases:**  
Prioritize checking for the presence of `generated` in the path first. If found, assign to `@example/sdk-tooling`. Otherwise, evaluate other conditions (e.g., `sdk/tests/` for quality, `payments` for payments) in order. Default to `@example/core` if none apply.
