---
name: OD-od01-h14
description: |
  **Skill for Instance H14**
---

**Skill for Instance H14**  
If the customer is a **Member** (`b`) and placed the order via the **App** (`c`), the promotion is **"Double points"**. This overrides other factors like order day (`f`) or subtotal (`d`).  

**Evidence**:  
- `b` (Member) and `c` (App) are both true in this case.  
- The submitted label "No promotion" was incorrect, confirming that the first condition (likely `b AND c`) triggers "Double points".  
- Other facts (`f`, `a`, `d`, `e`) are irrelevant here due to the priority of the first condition.  

**Unresolved Alternatives**:  
- The exact structure of the three conditions is not fully known, but `b AND c` is confirmed to trigger "Double points" in this case.  
- Other conditions (e.g., involving `f` or `d`) remain untested but are not required for this instance.  

**Future Guidance**:  
Prioritize checking `b` (Membership) and `c` (App) first, as their combination directly maps to "Double points" when true.
