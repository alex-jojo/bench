

**Skill for Promotion Selection:**

**Rule:**  
The promotion is determined by evaluating conditions in order. The first true condition triggers the corresponding label. If none are true, the default is "No promotion."  

**Conditions and Labels Mapping:**  
1. **Double points** applies if:  
   - **(a AND c AND d)** → First order, via app, subtotal ≥200  
   - **(b AND d AND e)** → Member, subtotal ≥200, includes store-brand item  

2. **CNY 20 off** applies if:  
   - **(d AND f)** → Subtotal ≥200 and placed on Saturday/Sunday  

3. **Free shipping** applies if:  
   - **(e AND f)** → Includes store-brand item and placed on Saturday/Sunday  

**Unresolved Alternatives:**  
- H02 (a, c, d, but feedback incorrect) suggests possible additional constraints (e.g., membership status or order day).  
- H13 (e, f, but label CNY 20 off) indicates ambiguity in conditions for store-brand items.  

**Instance-Specific Guidance:**  
Prioritize conditions (a, c, d) for Double points. If unmet, check (b, d, e). For CNY 20 off, prioritize (d, f). Free shipping requires (e, f). Default to "No promotion" otherwise.  

**Example:**  
- H06: (a, c, d) → Double points (correct).  
- H13: (e, f) → CNY 20 off (correct).  
- H02: (a, c, d) → Double points (incorrect, suggesting additional constraints).