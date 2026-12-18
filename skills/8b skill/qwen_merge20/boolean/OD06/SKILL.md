

**Skill:**  
When evaluating promotions, prioritize conditions in the following order:  
1. **e (store-brand item)** → "Free shipping"  
2. **f (Saturday/Sunday)** → "Free shipping"  
3. **a (first order) OR c (app)** → "Free shipping"  
4. **b (member) AND d (subtotal ≥200)** → "Double points"  
5. **d (subtotal ≥200)** → "CNY 20 off"  
6. **Default** → "No promotion"  

**Instance-Specific Guidance:**  
- **e, f, a, or c** are checked first to trigger "Free shipping" (as seen in H01, H03, H05, H14).  
- If **b and d** are true, "Double points" applies (H02, H06).  
- If **d** is true but other conditions are false, "CNY 20 off" applies (H12, H18).  
- If none of the conditions are met, default to "No promotion" (H04, H08).  

**Unresolved Alternatives:**  
- The exact priority of **a/c vs. d** in cases where both are true (e.g., H18) remains ambiguous. Feedback rules out "CNY 20 off" in such cases, but the correct label depends on unobserved condition ordering.  
- **e** overriding other conditions (e.g., d) is confirmed in H03, but conflicts may arise if **e** is evaluated after **d** in other scenarios.  

**Label Mapping:**  
- **e, f, a, or c** → **"Free shipping"**  
- **b AND d** → **"Double points"**  
- **d** → **"CNY 20 off"**  
- Else → **"No promotion"**