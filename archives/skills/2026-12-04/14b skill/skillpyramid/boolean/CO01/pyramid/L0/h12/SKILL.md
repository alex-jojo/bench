---
name: CO-co01-h12
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (i.e., the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments`), assign to **@example/payments**.  

**Supporting Evidence**  
- Trajectory H12: `sdk/tests/payments/v1/...` satisfies rule **a** (directory after `sdk/tests/` is `payments`), leading to the correct label `@example/payments`.  

**Unresolved Alternatives**  
- What if a file in `sdk/tests/payments/` has a filename ending in `.py` (fact **f**) but is in a subdirectory like `sdk/tests/payments/generated/` (which would trigger fact **c**)? The current rule prioritizes **a** over other facts, but this scenario could require further clarification.  

**Instance-Specific Guidance**  
Prioritize rule **a** (immediate `payments` directory under `sdk/src/` or `sdk/tests/`) first. If false, evaluate other conditions (e.g., `generated`, `v2`, `models` directories) in order of their priority. Default to `@example/core` if none apply.
