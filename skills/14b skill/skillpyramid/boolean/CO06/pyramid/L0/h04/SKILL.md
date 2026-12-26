---
name: CO-co06-h04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**

If a path starts with `sdk/tests/` and contains any of `generated`, `v2`, or `models` at any depth, assign it to `@example/sdk-tooling`. Otherwise, if it starts with `sdk/tests/` but lacks these components, default to `@example/core` unless another condition applies. This is supported by trajectory H04, where the path `sdk/tests/orders/v2/generated/...` triggered the `sdk-tooling` label, not `core`.

**Unresolved Alternatives:**  
- Could `generated`/`v2`/`models` in `sdk/src/` also map to `sdk-tooling`?  
- What if `sdk/tests/` paths without these components are assigned to `quality` or `core`?  

**Instance-Specific Guidance:**  
Prioritize `sdk-tooling` for `sdk/tests/` paths containing `generated`, `v2`, or `models`. Default to `core` only if no other condition matches.
