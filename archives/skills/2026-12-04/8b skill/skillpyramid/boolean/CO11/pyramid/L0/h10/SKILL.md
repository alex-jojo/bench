---
name: CO-co11-h10
description: |
  The observation establishes that paths starting with `sdk/tests/` are assigned to the `@example/quality` team. This is supported by the example where the path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` was incorrectly labeled as `@example/core`, confirming that the correct label for such paths is `@example/quality`.
---

The observation establishes that paths starting with `sdk/tests/` are assigned to the `@example/quality` team. This is supported by the example where the path `sdk/tests/orders/v1/custom/codecs/dispatch_codec.test.ts` was incorrectly labeled as `@example/core`, confirming that the correct label for such paths is `@example/quality`. 

**Skill:**  
When a path begins with `sdk/tests/`, the owning team is `@example/quality`. This is inferred from the trajectory where the path `sdk/tests/...` was correctly mapped to `@example/quality` (feedback confirmed correctness). However, other possibilities (e.g., overlapping conditions) remain untested.  

**Unresolved Alternative:**  
If a path contains `generated`, `v2`, or `models` directories (conditions c/d/e), the team might still be `@example/sdk-tooling` or `@example/core` in some cases, but this requires further observations.
