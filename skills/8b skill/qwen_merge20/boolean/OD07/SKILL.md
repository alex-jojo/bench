

**Skill:**  
Evaluate conditions in the following priority order:  
1. **If the customer is a member (b) or the order includes a store-brand item (e)** → Apply **"CNY 20 off"**.  
2. **If the subtotal ≥ CNY 200 (d)** → Apply **"CNY 20 off"**.  
3. **If the order is placed on Saturday/Sunday (f)** → Apply **"Free shipping"**.  
4. **Default**: If all conditions are false, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Prioritize** membership (b) and store-brand items (e) over other conditions for "CNY 20 off" (supported by H01, H04, H09).  
- **Subtotal ≥ CNY 200 (d)** triggers "CNY 20 off" or "Free shipping" depending on condition order (H02, H06, H20).  
- **Saturday orders (f)** may trigger "Free shipping" (H14, H19) or "CNY 20 off" (H09) based on precedence.  
- **First-order (a)** maps to "Double points" if no higher-priority conditions apply (H10, H11, H12).  

**Unresolved Alternatives:**  
- Conflicts exist between **e/f** and "CNY 20 off" vs. "Free shipping" (e.g., H09 vs. H19).  
- Condition order for **d AND c** (H06) or **e OR f** (H14) remains ambiguous.  
- "Double points" (a) may override other promotions if evaluated first.  

**Note:** This skill assumes conditions are ordered as above, but conflicts in mapping (e.g., e/f to "CNY 20 off" vs. "Free shipping") require further data to resolve.