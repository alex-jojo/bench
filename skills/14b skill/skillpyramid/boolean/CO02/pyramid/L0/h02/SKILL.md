---
name: CO-co02-h02
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**

- **Observation**: Paths starting with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**) directly map to `@example/payments`, regardless of deeper components like `v2` or `models`.  
- **Evidence**: Trajectory H02 confirms this: `sdk/src/payments/v2/...` was correctly labeled `@example/payments`.  
- **Unresolved Alternatives**: Could a path like `sdk/src/payments/generated/models/...` (satisfying **a**, **c**, and **e**) still map to `@example/payments`? The rules do not exclude this, but no feedback exists to confirm or refute it.  
- **Guidance**: Prioritize condition **a** (immediate `payments` directory after `sdk/src/` or `sdk/tests/`). Only if **a** is false, check subsequent conditions (e.g., **b**, **c**, **d**, **e**, **f**). Default to `@example/core` if none apply.
