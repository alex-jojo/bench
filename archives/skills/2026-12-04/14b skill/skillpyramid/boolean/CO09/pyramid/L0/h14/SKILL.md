---
name: CO-co09-h14
description: |
  **Skill:**
---

**Skill:**  
If a file path starts with `sdk/tests/` **and** contains any of `generated`, `v2`, or `models` directories at any depth, assign to `@example/quality`. This is because the presence of test directories (`sdk/tests/`) combined with code-generation or versioning/modeling components (`generated`, `v2`, `models`) indicates quality assurance work.  

**Example Trajectory Support:**  
- **H14** confirms this rule: `sdk/tests/orders/v1/generated/models/dispatch.test.ts` meets `sdk/tests/` (condition b) and contains `generated`/`models` (conditions c/e), triggering `@example/quality`.  

**Unresolved Alternatives:**  
- What if a file in `sdk/tests/` has none of `generated`, `v2`, or `models`? The default (`@example/core`) would apply, but this scenario hasn’t been observed yet.  
- Files in `sdk/src/` with `payments` (condition a) are explicitly assigned to `@example/payments`, but files in `sdk/src/` without `payments` may default to `@example/core` unless other conditions apply.  

**Future Guidance:**  
Prioritize condition checks in this order:  
1. `a` (payments directory) → `@example/payments`  
2. `b AND (c OR d OR e)` (test + generated/v2/models) → `@example/quality`  
3. `(c OR d OR e) AND f` (generated/v2/models + `.py`) → `@example/sdk-tooling`  
4. Default → `@example/core`
