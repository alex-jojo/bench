---
name: CO-co04-h05
description: |
  Provisional Skill for Path-to-Team Assignment
---

### Provisional Skill for Path-to-Team Assignment

**Observation from H05**:  
When the path starts with `sdk/tests/payments/`, the directory immediately after `sdk/tests/` is `payments`, satisfying **condition a**. This directly maps to the label `@example/payments`, confirmed by correct feedback.

**Key Rule**:  
If the directory **immediately after** `sdk/src/` or `sdk/tests/` is **exactly `payments`**, assign to `@example/payments` (condition a). This takes precedence over other conditions (e.g., `b` for paths starting with `sdk/tests/`).

**Unresolved Alternatives**:  
- What if a path starts with `sdk/src/payments/` but includes `generated/` or `models/`? Condition a still applies, but further testing is needed to confirm if deeper directories (e.g., `generated/models/`) override this.  
- Does `sdk/tests/payments/v2/...` (satisfying `d`) ever conflict with condition a? No, because condition a is evaluated first.

**Instance-Specific Guidance**:  
Prioritize **condition a** (payments directory directly under `sdk/src/` or `sdk/tests/`). Only if a is false, check subsequent conditions (e.g., `b` for `sdk/tests/` paths, `c` for `generated/`, etc.).
