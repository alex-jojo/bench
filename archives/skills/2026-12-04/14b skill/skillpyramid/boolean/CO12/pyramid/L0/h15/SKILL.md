---
name: CO-co12-h15
description: |
  **Skill:**
---

**Skill:**  
If a file path starts with `sdk/src/payments/` **and** contains a directory named `v2` or `models` at any depth (conditions `a` AND (`d` OR `e`)), or starts with `sdk/tests/` (condition `b`), assign it to **@example/quality**. Otherwise, if the path contains a `generated` directory (condition `c`), assign to **@example/sdk-tooling**. If the filename ends with `.py` (condition `f`), assign to **@example/core**. Default to **@example/payments** for all other cases.  

**Evidence:**  
- Trajectory H15: Path `sdk/src/payments/v2/custom/models/refund.ts` satisfies `a` (payments module) and `d`/`e` (v2/models), triggering the **@example/quality** rule.  
- Unresolved: Whether `v2`/`models` alone (without `a`) would still map to quality, or if `a` is required. No other trajectories test this.
