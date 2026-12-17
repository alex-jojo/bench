

**Skill:**  
The promotion is determined by the first true condition in the evaluation order. If **a (first order)** is true, the promotion is **"Double points"**. If **d (subtotal ≥ CNY 200)** is the first true condition, the promotion is **"CNY 20 off"**. If **f (Saturday/Sunday)** is the first true condition, the promotion is **"Free shipping"**. If none of the three conditions are met, the default is **"No promotion"**.  

**Instance-Specific Guidance:**  
- **Condition a (first order)** is explicitly linked to "Double points" in multiple sources (H01, H09, H12), but conflicts arise when **d** or **f** are prioritized.  
- **Condition d (subtotal ≥ CNY 200)** maps to **"CNY 20 off"** (H02) or **"Free shipping"** (H07), depending on context.  
- **Condition f (weekend)** is tied to "Double points" (H19) or "Free shipping" (H20), creating ambiguity.  
- The exact evaluation order of conditions is unresolved (e.g., **d** vs. **a** vs. **f**).  

**Unresolved Alternatives:**  
- If **d** is prioritized over **a**, "CNY 20 off" may override "Double points" (H02).  
- If **f** is evaluated first, "Free shipping" could apply despite **a** or **d** being true (H20).  
- The mapping of **d** to "Double points" (H14) or "CNY 20 off" (H02) remains inconsistent.  

**Label:** "Double points" (if **a** is the first true condition), "CNY 20 off" (if **d** is first), or "Free shipping" (if **f** is first). Default: "No promotion" if all conditions are false.