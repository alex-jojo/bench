

```markdown
**Skill:**  
Evaluate conditions in the following order:  
1. **If (b OR e)** is true → **"CNY 20 off"** (supported by H01, H04, H09, H19).  
2. **If (d)** is true → **"CNY 20 off"** (supported by H02, H20).  
3. **If (a AND b)** is true → **"Double points"** (supported by H10, H12).  
4. **If (f)** is true → **"Free shipping"** (supported by H09, H19).  
5. **Default** → **"No promotion"** (supported by H05, H07, H15).  

**Instance-Specific Guidance:**  
- Prioritize **b OR e** (membership or store-brand item) as the highest-priority condition for "CNY 20 off".  
- If **d** (subtotal ≥200) is true but **b OR e** is false, apply "CNY 20 off" (H20).  
- If **a AND b** is true (first order and member), apply "Double points" (H10, H12).  
- If **f** (weekend) is true and no prior conditions apply, apply "Free shipping" (H19).  
- If all conditions are false, default to "No promotion" (H05, H15).  

**Unresolved Alternatives:**  
- Conflicts arise when **a** (first order) alone triggers "CNY 20 off" (H17) versus "Double points" (H10, H12). This depends on whether **a** is evaluated before or after **b OR e**.  
- The mapping of **d** to "Free shipping" (H18) vs. "CNY 20 off" (H20) remains ambiguous without explicit condition structure.  
- The role of **c** (app) and **f** (weekend) in triggering promotions is partially inferred but not definitively resolved.  
```