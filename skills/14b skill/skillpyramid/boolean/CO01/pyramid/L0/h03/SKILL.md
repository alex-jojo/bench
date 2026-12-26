---
name: CO-co01-h03
description: |
  **Provisional Skill for This Instance**
---

**Provisional Skill for This Instance**  
If the path starts with `sdk/tests/payments/`, assign to `@example/payments`. This overrides other conditions (e.g., `generated`, `v2`, or `sdk/tests/` alone). The presence of `generated` or `v2` in the path does not override this rule. Default to `@example/core` only if none of the conditions apply.  

**Evidence**  
- Trajectory H03: Path `sdk/tests/payments/v2/generated/...` satisfies condition **a** (immediate `payments` directory under `sdk/tests/`), which maps to `@example/payments`. The incorrect submission of `@example/core` confirms that the rule prioritizes **a** over defaults.  

**Unresolved Alternatives**  
- Could condition **b** (path starts with `sdk/tests/`) map to `@example/quality`? Not confirmed here, as **a** takes precedence.  
- Could `generated` or `v2` (facts **c** and **d**) map to `@example/sdk-tooling`? Unlikely in this case, as **a** is true.  

**Guidance**  
Always check for `payments` as the immediate subdirectory of `sdk/src/` or `sdk/tests/` first. Only apply other conditions (e.g., `generated`, `v2`, or `sdk/tests/` alone) if **a** is false.
