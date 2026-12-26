---
name: CO-co06-h01
description: |
  Skill: Path Ownership for SDK Payments Module
---

### Skill: Path Ownership for SDK Payments Module

**Observation:**  
When a file path starts with `sdk/src/payments/` (i.e., satisfies condition **a**), the team ownership is **@example/payments**, regardless of deeper directory components like `v2` or `generated`.

**Evidence:**  
- Trajectory H01: The path `sdk/src/payments/v2/generated/codecs/refund_codec.py` satisfies **a** (immediate `payments` directory after `sdk/src/`). The submitted label `@example/sdk-tooling` was incorrect, confirming that **a** maps to `@example/payments`.

**Unresolved Alternatives:**  
- Other conditions (e.g., **c**, **d**, **f**) may apply to different teams in other contexts, but **a** takes precedence here. No evidence yet links **c**, **d**, or **f** to `@example/sdk-tooling` or other labels in this instance.

**Guidance:**  
Prioritize condition **a** when evaluating paths under `sdk/src/` or `sdk/tests/`. Only consider deeper conditions (e.g., **c**, **d**, **e**) if **a** is false.
