---
name: OD-od01-h16
description: |
  **Skill for Instance H16**
---

**Skill for Instance H16**  
When a customer places their **first order (a)** on a **weekend (f)**, the promotion **"CNY 20 off"** applies. This is supported by the observation in H16, where the order was the customer's first (prior_completed_orders = 0) and placed on Saturday (order_day = "Saturday"), triggering the promotion despite other facts (e.g., "Regular customer" status, low subtotal, third-party brands) being false.  

**Unresolved Alternatives**  
- The exact combination of conditions (e.g., whether "a AND f" is the first condition) is inferred but not explicitly confirmed by the task definition.  
- Other promotions (e.g., "Double points" or "Free shipping") could theoretically apply under different condition mappings, but no evidence contradicts this conclusion here.  

**Instance-Specific Guidance**  
For future cases with **a = true** and **f = true**, prioritize **"CNY 20 off"** unless overridden by a higher-priority condition. Verify that other facts (e.g., membership, channel, subtotal) are not part of the first condition in this instance.
