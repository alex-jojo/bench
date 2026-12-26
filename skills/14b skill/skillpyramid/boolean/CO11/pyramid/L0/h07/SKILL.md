---
name: CO-co11-h07
description: |
  Skill Induction for Path-to-Team Assignment
---

### Skill Induction for Path-to-Team Assignment

**Observations from Trajectory H07**  
- The path `sdk/tests/payments/v2/custom/models/refund.test.ts` was correctly labeled `@example/core`.  
- Key facts:  
  - **b** (starts with `sdk/tests/`) is **true**.  
  - **d** (contains `v2`) and **e** (contains `models`) are **true**.  
  - **a** (immediately after `sdk/src/` or `sdk/tests/` is `payments`) is **true**, but **not** the deciding factor here.  

**Provisional Rule**  
If a file path **starts with `sdk/tests/`** **and** contains either `v2` or `models` in its directory structure, assign it to `@example/core`.  

**Unresolved Alternatives**  
- The presence of `payments` (a) could imply `@example/payments`, but the example shows this is **not** the default outcome when `b` and `(d OR e)` are true.  
- The rule excludes cases where `c` (generated) or `f` (`.py` files) are present, which would trigger `@example/sdk-tooling` instead.  

**Instance-Specific Guidance**  
Prioritize the condition:  
`b AND (d OR e)` → `@example/core`  
This overrides other module-specific rules (e.g., `a`) unless explicitly contradicted by other facts.  

**Caveats**  
- This rule is derived from a single observation and may not generalize to all edge cases (e.g., nested `v2/models` in non-test paths).  
- Further testing is needed to confirm if `@example/core` is the intended team for all test files in `v2/models` directories.
