

**Skill:**  
When evaluating promotions, prioritize the following conditions in order:  
1. **a (first order)** → **"Double points"**  
2. **f (Saturday)** → **"Free shipping"**  
3. **d (subtotal ≥ CNY 200)** → **"CNY 20 off"**  
If all three conditions are false, apply **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Confirmed:**  
  - **a** (first order) triggers **"Double points"** (e.g., H01, H05, H09).  
  - **f** (Saturday) triggers **"Free shipping"** (e.g., H02, H06, H11).  
  - **d** (subtotal ≥ CNY 200) triggers **"CNY 20 off"** (e.g., H08, H13, H20).  
- **Unresolved Alternatives:**  
  - **e** (store-brand item) may trigger **"CNY 20 off"** if evaluated before **d**, but this is not explicitly confirmed.  
  - **c** (app channel) or **b** (membership) may interact with conditions but are not prioritized in this structure.  
  - **f** and **d** could overlap in triggering promotions, but the evaluation order resolves conflicts (e.g., **f** overrides **d** in H04).  

**Label Mapping:**  
- **a → "Double points"** (highest priority).  
- **f → "Free shipping"** (second priority).  
- **d → "CNY 20 off"** (third priority).  
- Default: **"No promotion"** if all three conditions are false.  

**Feedback Implications:**  
- If **"Double points"** is ruled out, prioritize **f** or **d**.  
- If **"Free shipping"** is invalid, check **d** or default.  
- Ensure conditions are ordered to avoid conflicts (e.g., **a** overrides **f**).  

**Note:** This structure assumes the three conditions are **a, f, d**. Adjustments may be needed if other facts (e.g., **e**) are part of the conditions.