---
name: OD-od05-h03
description: |
  **Provisional Skill for Instance H03**
---

**Provisional Skill for Instance H03**  
If the customer is a **Member** (`b`) **and** the merchandise subtotal is at least CNY 200 (`d`), apply **"CNY 20 off"**.  

**Observations:**  
- In H03, `b` (Member) and `d` (subtotal ≥ 200) were both true, and the correct label was **"CNY 20 off"**.  
- Other facts (`e`, `c`, `f`) were not required for this condition to trigger.  

**Unresolved Alternatives:**  
- It is unclear whether `e` (store-brand item) or `c`/`f` (app or weekend) might have influenced other conditions. However, the feedback confirms that the first applicable condition was `b AND d`.  

**Instance-Specific Guidance:**  
Prioritize checking for `b AND d` first. If true, apply **"CNY 20 off"**. If not, proceed to evaluate other conditions.
