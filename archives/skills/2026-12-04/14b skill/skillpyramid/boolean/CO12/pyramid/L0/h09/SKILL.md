---
name: CO-co12-h09
description: |
  **Skill:**
---

**Skill:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/` (condition **a**), assign `@example/payments`. Otherwise, if the path starts with `sdk/tests/` (condition **b**), assign `@example/sdk-tooling`. If the path contains `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), assign `@example/quality`. Default to `@example/core`.  

**Observations from H09:**  
- The path `sdk/tests/payments/v2/generated/models/refund.test.ts` satisfies **a** (starts with `sdk/tests/payments/`), so **a** is true.  
- The incorrect submission `@example/sdk-tooling` implies **b** was mistakenly prioritized over **a**.  
- The presence of `generated`, `v2`, and `models` (conditions **c**, **d**, **e**) suggests **@example/quality** might be a fallback, but **a** takes precedence.  

**Unresolved Alternatives:**  
- No evidence confirms the exact mapping of **b** or **c/d/e** to labels.  
- The default (`@example/core`) remains untested.  

**Instance-Specific Guidance:**  
Prioritize **a** > **b** > **c/d/e**. Use **@example/payments** for `payments/` subpaths, **@example/sdk-tooling** for `sdk/tests/` paths not under `payments`, and **@example/quality** for generated/v2/models files.
