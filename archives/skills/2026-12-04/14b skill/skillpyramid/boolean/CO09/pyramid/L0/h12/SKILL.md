---
name: CO-co09-h12
description: |
  **Provisional Skill for Path-to-Team Mapping**
---

**Provisional Skill for Path-to-Team Mapping**  
If a file path starts with `sdk/tests/` and contains a `v2` or `models` directory at any depth, assign it to `@example/quality`. This overrides the default `@example/core` label.  

**Evidence**  
- Trajectory `H12`: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` includes `v2` and `models` under `sdk/tests/`, which was incorrectly labeled `@example/core`. Correct label is `@example/quality`.  

**Unresolved Alternatives**  
- No evidence yet distinguishes between `@example/quality` and `@example/sdk-tooling` for paths with `v2/models` but without `payments`.  
- The role of `generated` directories remains untested in this instance.  

**Instance-Specific Guidance**  
Prioritize `@example/quality` for `sdk/tests/` paths containing `v2` or `models`. Use `@example/core` only when no other conditions apply.
