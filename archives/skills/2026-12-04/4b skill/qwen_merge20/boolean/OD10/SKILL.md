

**Skill:**  
If the customer is a first-order customer (a = true), the promotion is **"Double points"**. If the customer is a member (b = true) and the subtotal is ≥ CNY 200 (d = true), the promotion is **"CNY 20 off"**. If the order is placed on a weekend (f = true), the promotion is **"Free shipping"**. If none of these conditions are met, apply **"No promotion"**.  

**Unresolved Alternative:**  
The three conditions may involve complex combinations of facts (e.g., **a AND c**, **b AND d**, **e AND f**) that were not explicitly tested in this case. For example, if the first condition is **a AND c**, the promotion would be **"Double points"** when both are true. However, the feedback from H01 confirms that the three conditions were not met, leading to **"No promotion"**. Further data is needed to clarify the exact conditions.  

**Instance-Specific Guidance:**  
- **Check first-order status (a)** first. If true, apply **"Double points"**.  
- If not, check if the customer is a member (b) and subtotal ≥ CNY 200 (d). If true, apply **"CNY 20 off"**.  
- If not, check if the order is on a weekend (f). If true, apply **"Free shipping"**.  
- If none of these apply, default to **"No promotion"**.