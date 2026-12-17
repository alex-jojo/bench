

**Decision Policy**  
The correct promotion is determined by evaluating the following conditions in order:  

1. **If the customer is a member (b) or it's their first order (a)** → **"Double points"**.  
2. **If the order was placed through the app (c) or the subtotal is ≥ CNY 200 (d)** → **"CNY 20 off"**.  
3. **If the order includes a store-brand item (e) or was placed on Saturday/Sunday (f)** → **"Free shipping"**.  
4. **Default**: **"No promotion"** if none of the above conditions apply.  

**Rationale**  
- **Condition 1** prioritizes membership or first-order status for "Double points" (aligns with OD12-005's correct label).  
- **Condition 2** uses app channel or subtotal threshold for "CNY 20 off" (matches OD12-004 and OD12-006's cases).  
- **Condition 3** addresses store-brand items or weekend orders for "Free shipping" (resolves OD12-006's correct label).  
- **Default** ensures "No promotion" when no conditions are met (supports OD12-007's correct label).  

**Uncertainty**  
- Conflicts arise in OD12-004 (where "CNY 20 off" is correct but Condition 1 triggers "Double points"). This suggests overlapping conditions may require reevaluation.  
- The role of **a** (first order) and **b** (membership) in Condition 1 is inferred but unverified by explicit examples.  
- Edge cases (e.g., **e** and **d** both true) may require further analysis to resolve priority conflicts.  

**Final Skill**  
```  
1. (a OR b) → "Double points"  
2. (c OR d) → "CNY 20 off"  
3. (e OR f) → "Free shipping"  
Default: "No promotion"  
```