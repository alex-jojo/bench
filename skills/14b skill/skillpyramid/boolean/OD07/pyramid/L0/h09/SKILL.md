---
name: OD-od07-h09
description: |
  **Provisional Skill for Instance H09:**
---

**Provisional Skill for Instance H09:**

- **Observations:**  
  - When `b` (Membership: "Member") and `c` (Order via App) are both true, the promotion "CNY 20 off" applies.  
  - This is confirmed by trajectory H09, where these two facts were true, and the correct label was "CNY 20 off".  

- **Untested Possibilities:**  
  - Whether other combinations (e.g., `f` with `d` or `e`) could also trigger "CNY 20 off" or other promotions.  

- **Rule Out:**  
  - The promotion "Free shipping" or "Double points" is not triggered by `b` and `c` alone in this case.  

**Guidance for Future Cases:**  
If a customer is a member (`b`) and placed the order via the app (`c`), apply "CNY 20 off" unless a higher-priority condition is met.  

**Unresolved Alternatives:**  
Other conditions (e.g., involving `f` or `d`) may also apply depending on the order of evaluation.
