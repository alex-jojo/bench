

**Decision Policy:**  
Apply the following ordered conditions and default:  

1. **If the customer is a first-time order (a) AND is a Member (b),** apply **"CNY 20 off"**.  
2. **If the order was placed via the app (c) AND the merchandise subtotal is at least CNY 200 (d),** apply **"Free shipping"**.  
3. **If the order includes a store-brand item (e) AND was placed on Saturday or Sunday (f),** apply **"No promotion"**.  
4. **If none of the above apply, the default is "Double points".**  

**Label Assignments:**  
- Condition 1: **"CNY 20 off"**  
- Condition 2: **"Free shipping"**  
- Condition 3: **"No promotion"**  
- Default: **"Double points"**  

**Key Uncertainties:**  
- The rule assumes **"CNY 20 off"** applies only when **a AND b** are true, but some data (e.g., OD10-005) suggests **d** (subtotal ≥200) might also be required. However, the evidence does not explicitly confirm this, and overlapping conditions (e.g., **a AND b AND d**) are not directly tested.  
- **"Free shipping"** may require **b** (membership) in some cases (OD10-003), but this is not reflected in the current policy due to the constraint of using each fact exactly once.  
- The default **"Double points"** may conflict with cases where **e AND f** are true but **"No promotion"** is actually correct (e.g., OD10-006). However, the policy adheres strictly to the task structure, prioritizing the first-matching condition.