---
name: CO-co03-h05
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
When a file path starts with `sdk/tests/` and contains a `models` directory component (regardless of depth), the owning team is **@example/sdk-tooling**, not @example/quality. This overrides the default assumption that test files in `sdk/tests/` belong to quality.  

**Evidence:**  
- Trajectory H05: The path `sdk/tests/orders/v1/custom/models/dispatch.test.ts` includes `models` (fact e) and starts with `sdk/tests/` (fact b). The submission of @example/quality was incorrect, ruling out that label for this pattern.  
- Alternative: If `models` were absent, the default might apply, but its presence here triggers the `sdk-tooling` rule.  

**Unresolved Alternatives:**  
- Whether other combinations of `generated` (c) or `v2` (d) with `sdk/tests/` also map to `sdk-tooling` remains untested.  
- The role of file extensions (e.g., `.test.ts` vs. `.py`) in determining labels is not yet clarified.
