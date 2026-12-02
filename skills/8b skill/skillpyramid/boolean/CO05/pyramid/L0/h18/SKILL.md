---
name: CO-co05-h18
description: |
  The provided example path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` satisfies condition **c** (a directory component is exactly `generated`), which maps to the team `@example/core`. This aligns with the correct label submitted.
---

The provided example path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` satisfies condition **c** (a directory component is exactly `generated`), which maps to the team `@example/core`. This aligns with the correct label submitted. 

**Skill Induction:**  
Observations indicate that the presence of a directory named `generated`, `v2`, or `models` (facts **c**, **d**, or **e**) triggers the `@example/core` team. This is consistent with the example, where the `generated` directory directly activates condition **c**. However, the evidence does not rule out alternative mappings for these facts in other contexts. For instance, a file in `sdk/tests/payments/` (fact **a**) would map to `@example/payments`, while a file in `sdk/tests/` (fact **b**) maps to `@example/quality`. The default (`@example/sdk-tooling`) applies only if none of the conditions are met. 

**Instance-Specific Guidance:**  
- **Priority Rule:** If any directory component is `generated`, `v2`, or `models`, assign `@example/core`.  
- **Unresolved Alternative:** The mapping of `generated` directories to `@example/core` may vary in other cases (e.g., nested `generated` directories or files with `.py` extensions). Further observations are needed to confirm consistency.  

This skill is provisional and applies specifically to the observed trajectory.
