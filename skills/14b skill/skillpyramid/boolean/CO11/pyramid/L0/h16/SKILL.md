---
name: CO-co11-h16
description: |
  **Skill:**
---

**Skill:**  
When a path starts with `sdk/tests/` and contains both `generated` and `v2` directories (e.g., `sdk/tests/orders/v2/generated/...`), the correct team is **@example/core**, not `@example/sdk-tooling`. This overrides the test directory condition (b) due to the presence of generated code and versioning, which are managed by the core team.  

**Evidence:**  
- Trajectory H16: Path includes `generated` (c) and `v2` (d), which are strong indicators of core ownership.  
- The submitted `@example/sdk-tooling` was incorrect, ruling it out for this pattern.  

**Unresolved Alternatives:**  
- If `generated` or `v2` were absent, `sdk/tests/` might default to `@example/quality` or `@example/sdk-tooling` depending on other factors.  
- No evidence yet confirms whether `@example/quality` or `@example/core` handles generated test files specifically.  

**Future Guidance:**  
Prioritize `generated` and `v2` in paths over `sdk/tests/` when assigning to core. Test files in generated/v2 contexts likely belong to core, not tooling.
