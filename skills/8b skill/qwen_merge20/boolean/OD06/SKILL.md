

**Skill:**  
When evaluating promotions, prioritize the following conditions in this order:  
1. **Check if the order is the customer's first order (a)** or placed via the app (c). If true, apply **"Free shipping"**.  
2. **Check if the order includes a store-brand item (e)**. If true, apply **"Free shipping"**.  
3. **Check if the customer is a member (b)**. If true, apply **"Double points"**.  
4. **Check if the merchandise subtotal is ≥ CNY 200 (d)**. If true, apply **"CNY 20 off"**.  
5. **Check if the order was placed on a weekend (f)**. If true, apply **"Free shipping"**.  
6. If none of the above conditions are met, default to **"No promotion"**.  

**Unresolved Conflicts:**  
- **Condition Order Variability**: While "Free shipping" is frequently linked to a, c, e, or f, the exact priority between these conditions (e.g., e vs. d) depends on the instance. For example, H03 prioritizes e, while H12 prioritizes d.  
- **Membership (b) vs. Other Conditions**: If b is evaluated before d or a, "Double points" may override other promotions (e.g., H02). However, feedback from H01 and H07 suggests a/c often take precedence.  
- **Weekend (f) as a Condition**: H05 and H16 indicate f can trigger "Free shipping," but its priority relative to d or e is unresolved.  

**Guidance:**  
- **Prioritize a/c/e first** for "Free shipping" unless overridden by explicit rules (e.g., H02’s b AND d).  
- **Use b as a secondary condition** for "Double points" if a/c/e are false.  
- **Default to "No promotion"** if all conditions are false.  
- **Test for overlapping conditions** (e.g., a and b) to avoid conflicts.  

**Example Scenarios:**  
- **a = true**: "Free shipping" (H01).  
- **e = true**: "Free shipping" (H03).  
- **b = true and d = true**: "Double points" (H02) if b is prioritized, or "CNY 20 off" (H13) if d is prioritized.  
- **f = true**: "Free shipping" (H05) if f is checked before d/e.  

This skill balances observed priorities (a/c/e first) with unresolved conflicts, ensuring consistency while acknowledging variability in condition order.