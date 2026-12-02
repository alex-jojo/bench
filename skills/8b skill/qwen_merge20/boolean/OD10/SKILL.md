

**Skill for Future Cases**  
Evaluate the three conditions in order, prioritizing the following mappings:  
1. **Condition 1**: `(a AND c)` → **"Double points"** (first-order via app).  
2. **Condition 2**: `(b AND d)` → **"CNY 20 off"** (member with subtotal ≥200).  
3. **Condition 3**: `(e OR f)` → **"Free shipping"** (store-brand or weekend order).  
Default: **"No promotion"** (if all conditions are false).  

**Instance-Specific Guidance**  
- **Priority**: Check **Condition 1 (a AND c)** first. If true, apply "Double points" regardless of other facts.  
- **Membership Threshold**: If **Condition 2 (b AND d)** is true, apply "CNY 20 off" even if **Condition 1** is false.  
- **Store/Weekend**: **Condition 3 (e OR f)** applies only if both **Condition 1** and **Condition 2** are false.  
- **Unresolved Conflicts**:  
  - If **a** is true but **c** is false, **Condition 1** fails. Check **Condition 2** or **Condition 3**.  
  - If **b** is true but **d** is false, **Condition 2** fails. Check **Condition 3**.  
  - If **e** or **f** is true but **Condition 1**/**Condition 2** are false, **Condition 3** applies.  

**Example Scenarios**  
- **a = true, c = true** → **"Double points"** (H12, H14).  
- **b = true, d = true** → **"CNY 20 off"** (H03, H11).  
- **e = true, f = true** → **"Free shipping"** (H02, H09).  
- **All conditions false** → **"No promotion"** (H01, H18).  

**Unresolved Alternatives**  
- If **Condition 1** is `(a)` alone (not `a AND c`), "Double points" may apply even without the app.  
- If **Condition 2** is `(b)` alone (not `b AND d`), "CNY 20 off" may trigger with membership alone.  
- If **Condition 3** is `(e)` alone (not `e OR f`), "Free shipping" may apply with store-brand items only.  

**Note**: The exact condition syntax (AND/OR combinations) remains unresolved, but the priority order of conditions is critical. Always evaluate **Condition 1** first, then **Condition 2**, then **Condition 3**.