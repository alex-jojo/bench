

**Skill**:  
Evaluate the conditions in the following order:  
1. **If the order includes a store-brand item (e)**: Apply **"Free shipping"**.  
2. **If the order was placed via the app (c)**: Apply **"CNY 20 off"**.  
3. **If the merchandise subtotal is at least CNY 200 (d)**: Apply **"Free shipping"**.  
4. **Default**: If all conditions are false, apply **"No promotion"**.  

**Instance-Specific Guidance**:  
- **Priority for "Free shipping"**: Conditions `e` (store-brand) and `d` (subtotal ≥200) both map to "Free shipping," but `e` takes precedence in the evaluation order (as seen in H04, H14, and H19).  
- **App channel (c)**: Triggers "CNY 20 off" if evaluated before `d` (as in H01, H05, H10, H17, H18).  
- **Unresolved Conflicts**:  
  - If `d` is evaluated before `c`, "CNY 20 off" may override "Free shipping" (H02).  
  - If `f` (Saturday) is part of the conditions, it may trigger "Free shipping" if prioritized (H06, H08).  
  - "Double points" is linked to `a` (first order) and `b` (member) but is only valid if these conditions are explicitly included in the ordered list (H09, H20).  

**Unresolved Alternatives**:  
- The exact order of conditions (e.g., `f` vs. `d`) may vary by instance, affecting promotions.  
- "Double points" is not universally tied to `a` or `b` without explicit condition mapping.  
- The default "No promotion" applies only if all three conditions (`e`, `c`, `d`) are false.  

**Note**: This skill prioritizes `e` and `d` for "Free shipping" and `c` for "CNY 20 off," but conflicts may arise if conditions are reordered. Verify the evaluation sequence based on instance-specific data.