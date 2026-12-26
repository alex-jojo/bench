---
name: CO-co05-h15
description: |
  The example path \"sdk/tests/orders/v2/custom/models/dispatch.test.ts\" satisfies **condition b** (starts with `sdk/tests/`) and **condition d** (contains `v2`) and **condition e** (contains `models`). However, the correct label is `@example/core`, which implies that **none of the three conditions** are applied, and the **default** is used. This suggests a mapping where:
---

The example path "sdk/tests/orders/v2/custom/models/dispatch.test.ts" satisfies **condition b** (starts with `sdk/tests/`) and **condition d** (contains `v2`) and **condition e** (contains `models`). However, the correct label is `@example/core`, which implies that **none of the three conditions** are applied, and the **default** is used. This suggests a mapping where:

- **Condition 1**: `a` (payments) → `@example/payments`  
- **Condition 2**: `(c OR d OR e)` (generated/v2/models) → `@example/sdk-tooling`  
- **Condition 3**: `b` (starts with `sdk/tests/`) → `@example/quality`  
- **Default**: `@example/core`  

But the example's correct label contradicts this, as `b` is true. This implies the **default** is used despite `b` being true, suggesting a possible error in the initial assumptions. However, the example's feedback confirms the label is `@example/core`, so the path must not meet any of the three conditions. This could mean the conditions are structured differently, such as:

- **Condition 1**: `a` → `@example/payments`  
- **Condition 2**: `(c OR d OR e)` → `@example/sdk-tooling`  
- **Condition 3**: `f` (filename ends with `.py`) → `@example/quality`  
- **Default**: `@example/core`  

In this case, the example's path fails all three conditions (`f` is false, `a` and `b` are false), leading to the default. This aligns with the example's correct label.  

**Skill Induction**:  
Observations show that paths with `v2` or `models` directories (condition d/e) map to `@example/sdk-tooling`, and paths starting with `sdk/tests/` (condition b) map to `@example/quality`. However, the example's correct label `@example/core` suggests the default is used when none of the conditions apply. This indicates that the default is the fallback, but the exact mapping of conditions to labels requires further validation. Unresolved: The example's path satisfies condition b, yet the label is the default, implying a possible error in the initial condition hierarchy. Future cases should prioritize checking for `v2`/`models` directories first, then `sdk/tests/`, and finally the filename extension.
