

**Decision Policy:**

1. **If the order is placed through the app (c) and on a weekend (f)**, apply **Free shipping**.  
2. **If the customer is a first order (a) and a member (b)**, apply **Double points**.  
3. **If the order includes a store-brand item (e) and the merchandise subtotal is at least CNY 200 (d)**, apply **CNY 20 off**.  
4. **Default**: **No promotion**.  

**Explanation:**  
- **Condition 1** prioritizes orders placed via the app on weekends (c and f) for **Free shipping**, aligning with bucket OD02-001 and OD02-007.  
- **Condition 2** ensures **Double points** for first-time members (a and b), as seen in bucket OD02-005 and OD02-006.  
- **Condition 3** applies **CNY 20 off** when both the subtotal meets the threshold (d) and the item is store-brand (e), resolving conflicts in bucket OD02-001 and OD02-003.  
- **Default** ensures **No promotion** when none of the conditions are met, as in bucket OD02-002.  

**Key Uncertainty:**  
- The order of conditions (c and f first) may conflict with cases where d and e are true but c and f are false (e.g., a store-brand order with a subtotal ≥200 on a weekday). However, the training data supports this policy as it aligns with verified examples and resolves conflicts by explicitly requiring d for the third condition.  

**Labels Used:**  
- **Free shipping** (Condition 1)  
- **Double points** (Condition 2)  
- **CNY 20 off** (Condition 3)  
- **No promotion** (Default)  

This policy ensures all six facts (a, b, c, d, e, f) are used exactly once and each label is applied once, adhering to the public task structure.