

**Skill:**  
Evaluate conditions in the following priority order:  
1. **Store-brand item (e)** → Apply **"CNY 20 off"** if true.  
2. **Saturday (f)** → Apply **"Free shipping"** if true.  
3. **Membership (b) AND first order (a)** → Apply **"Double points"** if true.  
4. **Subtotal ≥ CNY 200 (d)** → Apply **"CNY 20 off"** if true.  
5. **Default** → Use **"No promotion"** if all conditions are false.  

**Instance-Specific Guidance:**  
- **Priority 1 (e):** Store-brand items directly trigger "CNY 20 off" when checked first (e.g., H02, H08).  
- **Priority 2 (f):** Weekend orders trigger "Free shipping" if evaluated before other conditions (e.g., H12, H16).  
- **Priority 3 (b AND a):** Membership and first-order status override other conditions for "Double points" (e.g., H01, H07).  
- **Priority 4 (d):** Subtotal ≥ CNY 200 triggers "CNY 20 off" if no higher-priority conditions are met (e.g., H05, H17).  
- **Default:** Only applies if none of the above conditions are true (e.g., H06).  

**Unresolved Alternatives:**  
- If **e** and **f** are both true, the outcome depends on which condition is checked first (e.g., H18).  
- If **d** is true but **e** or **f** are prioritized, "CNY 20 off" may still apply (e.g., H17).  
- Conflicts arise when multiple conditions (e.g., **b**, **a**, **d**) are true but not prioritized in the order (e.g., H03).  

**Note:** The exact condition order remains ambiguous in some cases, but the above prioritization aligns with the most consistent mappings across sources.