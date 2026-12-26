---
name: OD-od06-h04
description: |
  **Skill for Instance H04:**
---

**Skill for Instance H04:**  
When the order is the customer's first (a=**true**), but membership is "Regular customer" (b=**false**), subtotal is <CNY 200 (d=**false**), no store-brand items (e=**false**), and placed on a weekday (f=**false**), **no promotion** applies. This confirms the default rule is triggered when all three conditions are false.  

**Unresolved Alternatives:**  
The specific conditions (e.g., which facts compose the three conditions) are not fully determined here. For example, the conditions could involve combinations like (a AND b), (c AND d), (e OR f), but this example only confirms that **none** of the three conditions were met. Other scenarios (e.g., a different combination of facts) might still apply in future cases.  

**Instance-Specific Guidance:**  
If a=**true**, c=**true**, and other facts are false, prioritize checking whether the conditions include (a AND b), (c AND d), or (e OR f). If all are false, default to **"No promotion"**.
