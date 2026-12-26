---
name: OD-od03-h09
description: |
  **Skill:**
---

**Skill:**  
For orders with `prior_completed_orders = 0` **and** placed on **Saturday/Sunday** (`order_day = "Saturday"` or `"Sunday"`), apply **"Double points"**. This overrides the default "No promotion" when both conditions are met.  

**Observations from H09:**  
- `a` (first order) = **true**  
- `f` (weekend order) = **true**  
- Other conditions (`b`, `c`, `d`, `e`) = **false**  

**Untested Possibilities:**  
- Whether other combinations (e.g., `a` alone or `f` alone) could trigger promotions.  
- Whether promotions like "CNY 20 off" or "Free shipping" apply to other fact combinations not observed here.  

**Evidence Rules Out:**  
- "No promotion" is incorrect when `a` and `f` are both true.  
- Promotions tied to `b`, `c`, `d`, or `e` do not apply here.  

**Future Guidance:**  
If an order is the customer’s first (`a = true`) and placed on a weekend (`f = true`), select **"Double points"**. Otherwise, evaluate other conditions or default to "No promotion".  

**Cited Trajectory:** H09 (incorrect submission of "No promotion" confirmed).
