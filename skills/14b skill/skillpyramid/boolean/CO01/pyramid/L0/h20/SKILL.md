---
name: CO-co01-h20
description: |
  **Skill:**
---

**Skill:**  
If a path starts with `sdk/tests/` and contains a directory component `generated`, `v2`, or `models` at any depth (e.g., `sdk/tests/orders/v1/generated/...`), assign to `@example/quality`. If it starts with `sdk/tests/` but lacks these components, assign to `@example/sdk-tooling`. If the directory immediately after `sdk/src/` or `sdk/tests/` is `payments`, assign to `@example/payments`. Otherwise, use `@example/core`.  

**Observations:**  
- Trajectory `H20` shows that `generated` in the path (even under `orders`) triggers `@example/quality`, not `@example/sdk-tooling`.  
- The presence of `generated` (fact c) overrides the `sdk/tests/` prefix (fact b) in this structure.  

**Unresolved Alternatives:**  
- Whether `v2` or `models` (facts d, e) alone would also trigger `@example/quality` without `generated` (tested in this case).  
- How nested `payments` directories (e.g., `sdk/src/other/payments/...`) are handled (fact a).  

**Instance-Specific Guidance:**  
Prioritize fact c (generated), d (v2), or e (models) at any depth over fact b (sdk/tests/) when evaluating paths under `sdk/tests/`.
