

**Skill:**  
The promotion is determined by the first true condition in the ordered sequence of three conditions. The conditions and their corresponding promotions are as follows:  

1. **If the first true condition is:**  
   - **a (first order) AND b (member)** → **"Double points"** (e.g., H06, H11).  
   - **a (first order) alone** → **"Free shipping"** (e.g., H01, H12).  
   - **e (store-brand item)** → **"Free shipping"** (e.g., H03, H14, H17, H20).  
   - **d (subtotal ≥ CNY 200)** → **"CNY 20 off"** (e.g., H02, H15).  
   - **c (app) OR f (Saturday)** → **"Free shipping"** (e.g., H07, H15, H20).  

2. **If none of the conditions are true** → **"No promotion"** (default, e.g., H04, H08, H09).  

**Instance-Specific Guidance:**  
- **Prioritize conditions in the order they are evaluated.** For example, if "a AND b" is the first condition and true, "Double points" applies. If "e" is the first true condition, "Free shipping" applies.  
- **Conflicts arise when the same fact (e.g., a) is part of different conditions.** For instance, "a" alone might trigger "Free shipping," but "a AND b" triggers "Double points." The exact condition structure determines the outcome.  

**Unresolved Alternatives:**  
- Could **a** alone (without b) trigger "Double points" in other scenarios?  
- Is **d (subtotal ≥200)** always linked to "CNY 20 off," or could it also trigger "Free shipping" if evaluated first?  
- Could **c (app)** or **f (Saturday)** override other conditions if prioritized earlier?  

**Note:** The skill assumes the conditions are structured to align with observed mappings but cannot resolve conflicts where the same fact (e.g., a) appears in different conditions with varying promotions. Future cases must evaluate the exact condition order and structure.