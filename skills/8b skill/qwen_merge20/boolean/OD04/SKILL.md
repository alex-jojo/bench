

**Skill:**  
When evaluating promotions, prioritize the following condition order: **d (subtotal ≥ CNY 200)**, **a (first order)**, and **e (store-brand item)**. If any condition is met, the first true condition determines the promotion.  
- **d (subtotal ≥ CNY 200)** maps to **"Free shipping"** or **"CNY 20 off"** depending on context (e.g., H02, H07, H14).  
- **a (first order)** maps to **"Double points"** (confirmed in H01, H09, H12, H14).  
- **e (store-brand item)** may trigger **"CNY 20 off"** or **"Double points"** (H04, H13, H14).  
- The default **"No promotion"** applies only if all conditions are false.  

**Unresolved Conflicts:**  
- **d**'s label is ambiguous (e.g., "Free shipping" in H07 vs. "Double points" in H14).  
- **e**'s promotion depends on condition order (e.g., H04 vs. H13).  
- **a**'s priority over **d** is inconsistent (H02 vs. H01).  

**Instance-Specific Guidance:**  
- If **d** is the first true condition, use **"Free shipping"** unless overridden by other evidence.  
- If **a** is the first true condition, use **"Double points"**.  
- If **e** is the first true condition, test for **"CNY 20 off"** or **"Double points"** based on additional context.  
- Verify condition evaluation order in ambiguous cases (e.g., H02, H14).  

**Label:** "Double points" (if **a** is the first true condition) or "Free shipping" (if **d** is first and unambiguous).