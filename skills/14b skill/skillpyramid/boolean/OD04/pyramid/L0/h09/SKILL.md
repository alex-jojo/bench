---
name: OD-od04-h09
description: |
  **Skill for Instance H09:**
---

```markdown
**Skill for Instance H09:**

If the customer is a **Member** and the order was placed on a **Saturday or Sunday**, the promotion is **"Free shipping"**. This overrides other conditions, including the **CNY 20 off** promotion (which applies only if the subtotal ≥200 and no store-brand item is present). 

**Observations:**
- The order meets **b** (Member) and **f** (Saturday), triggering **Free shipping**.
- The submitted **"CNY 20 off"** is incorrect because the **third condition** (b AND f) takes precedence over the **second condition** (d AND NOT e).

**Unresolved Alternative:**  
If the **third condition** (b AND f) were not present, the **second condition** (d AND NOT e) would apply, yielding **CNY 20 off**. However, the feedback confirms that **Free shipping** is the correct label here.
```
