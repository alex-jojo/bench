

**Skill:**  
If the customer is a member (fact b) and placed the order through the app (fact c), the promotion is **"Double points"**.  
If the order was placed on Saturday or Sunday (fact f) and the above condition is false, the promotion is **"Free shipping"**.  
If the merchandise subtotal before discounts and shipping is at least CNY 200 (fact d) and the above conditions are false, the promotion is **"CNY 20 off"**.  
If none of the above conditions are met, the promotion is **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Prioritize** conditions in the order: `b AND c` → `f` → `d`. This aligns with H01 (b+c → "Double points"), H02 (f → "Free shipping"), H08 (d → "CNY 20 off"), and H20 (d → "CNY 20 off").  
- **Unresolved Conflicts:**  
  - **Condition Overlap:** If `d` (subtotal ≥200) and `f` (weekend) are both true, `f` takes precedence due to its earlier evaluation order.  
  - **Store-brand items (e):** No clear mapping to a promotion in the provided examples; further data is needed to resolve.  
  - **First-order (a):** H12 and H14 suggest `a` (first order) may trigger "CNY 20 off" or "Double points," but this conflicts with H01's `b+c` priority.  

**Unresolved Alternatives:**  
- If `a` (first order) is true and `b+c` is false, the promotion could be "CNY 20 off" (H12) or "Double points" (H14), depending on condition order.  
- If `e` (store-brand item) is true and no higher-priority condition is met, the promotion may or may not apply, as seen in H10 and H15.  

**Label Mapping:**  
- **Double points** → `b AND c`  
- **Free shipping** → `f`  
- **CNY 20 off** → `d`  
- **No promotion** → All conditions false.  

This skill synthesizes the majority of observed patterns while acknowledging unresolved ambiguities in condition prioritization and fact mappings.