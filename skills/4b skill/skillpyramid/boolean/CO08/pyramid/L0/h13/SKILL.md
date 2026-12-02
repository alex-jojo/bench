---
name: CO-co08-h13
description: |
  The path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfies condition **a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. The submitted label `@example/sdk-tooling` is incorrect because condition **a** takes precedence over other conditions.
---

The path `sdk/tests/payments/v2/custom/models/refund.test.ts` satisfies condition **a** (the directory immediately after `sdk/tests/` is `payments`), which maps to the team `@example/payments`. The submitted label `@example/sdk-tooling` is incorrect because condition **a** takes precedence over other conditions. 

**Skill Induction**:  
The path's directory structure (`payments` immediately after `sdk/tests/`) unambiguously assigns the team to `@example/payments`. However, the presence of `v2` and `models` directories (conditions **d** and **e**) could theoretically conflict if they were prioritized, but **a** is evaluated first. This confirms that **a** is a definitive rule when `payments` is directly under `sdk/tests/`. 

**Unresolved Alternative**:  
If the path were `sdk/tests/generated/models/file.py`, it would satisfy **c** and **e**, but **a** is still valid if `payments` is directly under `sdk/tests/`. This highlights that **a** and **c/e** can coexist, but **a** takes priority. 

**Instance-Specific Guidance**:  
Always check if `payments` is directly under `sdk/tests/` first. If so, use `@example/payments`. Otherwise, evaluate other conditions.
