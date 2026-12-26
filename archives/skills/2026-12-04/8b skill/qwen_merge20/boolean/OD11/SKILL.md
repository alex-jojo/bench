

**Skill:**  
Evaluate promotions in the following priority order:  
1. **Double points** applies if the customer is a member (b) and placed the order via the app (c) **and** it's their first order (a).  
2. **CNY 20 off** applies if the subtotal (d) is ≥ CNY 200.  
3. **Free shipping** applies if the order includes a store-brand item (e) **or** was placed on Saturday/Sunday (f).  
4. **No promotion** is the default if none of the above conditions are met.  

**Instance-Specific Guidance:**  
- **Priority 1 (Double points)** requires **all three facts (a, b, c)** to be true.  
- **Priority 2 (CNY 20 off)** depends solely on **d** being true.  
- **Priority 3 (Free shipping)** triggers if **e or f** is true, but **e** (store-brand item) takes precedence over **f** (weekend) if both are true.  
- **Unresolved Alternatives:**  
  - If conditions use **OR** logic (e.g., (a OR b) for Double points), outcomes may vary.  
  - If **e** and **f** are evaluated in a different order, Free shipping might override CNY 20 off.  
  - Conflicts between **a, b, c** and other conditions (e.g., d) are resolved by prioritizing the first true condition.  

**Label Mapping:**  
- **Double points** ← (a AND b AND c)  
- **CNY 20 off** ← d  
- **Free shipping** ← (e OR f)  
- **No promotion** ← default (all conditions false)  

This structure aligns with observed patterns (e.g., H05, H19) and resolves conflicts by prioritizing explicit combinations (a, b, c) over standalone facts (d, e, f). Unresolved ambiguities involve condition logic (AND/OR) and order of evaluation, but the default ensures consistency when no qualifying facts are met.