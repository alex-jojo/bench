---
name: CO-co03-h11
description: |
  Skill Induction:
---

The correct team for the file path `sdk/tests/payments/v2/custom/models/test_refund.py` is determined by evaluating the conditions in order. The path starts with `sdk/tests/` (condition **b** is true), and it contains the directory `v2` (condition **d** is true). Since **b** is evaluated first and the presence of `v2` (a valid **d** directory) satisfies the combined condition **b AND (d OR e)**, the team is **@example/sdk-tooling**. This aligns with the correct feedback provided.

### Skill Induction:
**Skill:** If a file path starts with `sdk/tests/` and contains any of the directories `generated`, `v2`, or `models`, the team is **@example/sdk-tooling**. If the path starts with `sdk/tests/` and the directory immediately after is `payments`, the team is **@example/payments**. Otherwise, the default is **@example/core**.

**Unresolved Alternatives:**  
- The presence of `models` (condition **e**) could also trigger the **@example/sdk-tooling** team, but the example relies on **v2** (condition **d**) to confirm the team.  
- The order of conditions (e.g., **b** vs. **a**) is critical, as **b** takes precedence over **a** in this case.  

**Instance-Specific Guidance:**  
- Always check **b** first (path starts with `sdk/tests/`).  
- If **b** is true, verify for **c**, **d**, or **e** directories at any depth.  
- If **a** is true (directory after `sdk/tests/` is `payments`), it is only valid if **b** is false.  

**Label:** `@example/sdk-tooling` (correct for this path).
