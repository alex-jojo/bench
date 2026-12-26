---
name: CO-co01-h02
description: |
  Provisional Skill for File Ownership Determination
---

### Provisional Skill for File Ownership Determination

**Observation:**  
When a file path starts with `sdk/src/payments/` (satisfying condition **a**) and contains directory components like `generated`, `v2`, or `models` (conditions **c**, **d**, or **e**), but the filename does **not** end with `.py` (condition **f** is false), the file defaults to the `@example/core` team. This occurs because:  
- **Condition 1** (a) is true, but **c/d/e** being true invalidates it (since the rule likely requires **a** and **not** **c/d/e**).  
- **Condition 3** (c/d/e) is true, but **f** is false, so it fails.  
- **Condition 2** (b) is false.  

**Example:**  
Path `sdk/src/payments/v2/generated/codecs/refund_codec.ts` triggers **a** and **c/d**, but **f** is false. All three conditions fail, so the **default** `@example/core` is applied.  

**Unresolved Alternatives:**  
- If the filename were `.py`, **condition 3** would apply (assuming **c/d/e** and **f** are both true), leading to `@example/sdk-tooling`.  
- If **c/d/e** were absent, **condition 1** would apply, leading to `@example/payments`.  

**Supporting Trajectory ID:** H02.  

**Instance-Specific Guidance:**  
- Prioritize **c/d/e** and **f** when evaluating paths under **a**.  
- Avoid assuming **a** implies `@example/payments` if **c/d/e** is present.
