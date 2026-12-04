---
name: OD-od10-h12
description: |
  **Provisional Skill for Instance H12**
---

**Provisional Skill for Instance H12**  
If the customer is a **first-time order** (`a = true`) **and** a **Member** (`b = true`), the promotion is **"Double points"**, not "No promotion."  

**Observations:**  
- The order is the customer's first (`prior_completed_orders = 0`) and they are a Member (`membership_status = "Member"`).  
- The submitted label "No promotion" was incorrect, confirming that **a combination of a and b** triggers a promotion.  

**Unresolved Alternatives:**  
- The exact condition structure (e.g., `a AND b` vs. `a OR b`) is not fully confirmed, but the feedback rules out "No promotion" when both a and b are true.  
- Other conditions (e.g., involving `c`, `d`, or `e`) are not triggered here.  

**Future Guidance:**  
Prioritize checking if **a AND b** are true first, as this combination overrides the default "No promotion" in this instance.
