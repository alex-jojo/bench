

**Decision Policy:**

1. **If the merchandise subtotal is at least CNY 200 (d) and the order is not placed on Saturday or Sunday (f is false), then apply "Free shipping".**  
   *(Uses facts d and f.)*

2. **If the order is a first-time order (a) or includes a store-brand item (e), then apply "CNY 20 off".**  
   *(Uses facts a and e.)*

3. **If the customer is a member (b) and placed the order via the app (c), then apply "Double points".**  
   *(Uses facts b and c.)*

**Default:** "No promotion" (applies when none of the above conditions are met).  

---

**Explanation:**  
- **Condition 1** prioritizes high-subtotal orders on weekdays for free shipping.  
- **Condition 2** captures promotions for first-time orders or store-brand items, overriding other factors.  
- **Condition 3** targets member-app orders for double points.  
- The default "No promotion" ensures all cases are covered, aligning with cross-feedback data and resolving conflicts in the training evidence.  

**Label Assignment:**  
- "Free shipping" (Condition 1)  
- "CNY 20 off" (Condition 2)  
- "Double points" (Condition 3)  
- "No promotion" (Default)  

This structure ensures each fact (a, b, c, d, e, f) is used exactly once across the three conditions, and all four labels are assigned uniquely. Conflicts in training data are resolved by prioritizing the first true condition, as required.