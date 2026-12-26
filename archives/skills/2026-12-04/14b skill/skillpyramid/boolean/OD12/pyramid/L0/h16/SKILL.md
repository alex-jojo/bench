---
name: OD-od12-h16
description: |
  **Skill for Instance H16**
---

**Skill for Instance H16**  
When a customer is a **Member** (b) **and** the merchandise subtotal is ≥ CNY 200 (d), the promotion **"CNY 20 off"** applies. This combination satisfies the first true condition in the ordered evaluation, overriding other possibilities.  

**Key Observations**:  
- **Supported by**: Trajectory H16 (correct submission).  
- **Untested possibilities**: Whether other conditions (e.g., involving `f` or `e`) could also trigger "CNY 20 off" in different scenarios.  
- **Rules out**: The promotion is not triggered by `a` (non-first order), `c` (website channel), or `e` (no store-brand items).  

**Future Guidance**: Prioritize checking for **(b AND d)** first when evaluating promotions for Members with high subtotals. If false, proceed to test other conditions.
