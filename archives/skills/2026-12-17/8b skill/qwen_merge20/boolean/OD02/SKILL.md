

**Skill:**  
Evaluate the following conditions in order. Use the first true condition to determine the promotion:  
1. **If the order is the first order (a) or placed through the app (c)** → **"Double points"**  
2. **If the customer is a member (b) or the subtotal meets the threshold (d ≥ CNY 200)** → **"CNY 20 off"**  
3. **If the order includes a store-brand item (e) or placed on a weekend (f)** → **"Free shipping"**  
Default: **"No promotion"**  

**Guidance:**  
- **Prioritize conditions 1–3** in that order. For example, a first-order (a) or app placement (c) overrides other conditions.  
- **Membership (b) and subtotal (d)** are key for "CNY 20 off", while **store-brand (e) and weekend (f)** trigger "Free shipping".  
- **Unresolved conflicts**:  
  - If **a AND b** (first order + member) are true, "Double points" takes precedence over "CNY 20 off".  
  - If **d** (subtotal ≥200) is true but **a/c** are false, "CNY 20 off" applies.  
  - If **e/f** are true but earlier conditions are false, "Free shipping" applies.  
- **Default**: Only applies if all three conditions are false.  

**Instance-Specific Notes:**  
- **Condition 1** (a/c) is critical for "Double points" in first-time orders or app placements.  
- **Condition 2** (b/d) is tied to membership or subtotal thresholds, often leading to "CNY 20 off".  
- **Condition 3** (e/f) maps to "Free shipping" for store-brand items or weekend orders.  
- **Conflicts**: Ensure condition order aligns with feedback (e.g., app placement (c) overrides store-brand (e) in some cases).  

**Example**:  
- If **a = true** (first order), **"Double points"** applies immediately.  
- If **d = true** (subtotal ≥200) and **a/c = false**, **"CNY 20 off"** is selected.  
- If **e = true** (store-brand) and earlier conditions are false, **"Free shipping"** is chosen.