---
name: CO-co01-h18
description: |
  Skill for Future Cases
---

### Skill for Future Cases

**Observation:**  
When a path starts with `sdk/src/payments/` or `sdk/tests/payments/`, **condition a** is satisfied, and the team is **@example/payments**, regardless of deeper components like `v2`, `custom`, or `codecs`.

**Supporting Trajectory ID:**  
- **H18** confirms that paths under `sdk/src/payments/` (e.g., `sdk/src/payments/v2/custom/codecs/refund_codec.py`) map to **@example/payments**, not **@example/sdk-tooling**.

**Unresolved Alternatives:**  
- No evidence yet rules out other conditions (e.g., `generated` or `models` directories) overriding this rule in edge cases.  
- The presence of `v2` or `custom` subdirectories does not change the outcome under condition a.

**Instance-Specific Guidance:**  
Prioritize **condition a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) first. Only if a is false, check other conditions (e.g., `generated`, `models`, or file type).
