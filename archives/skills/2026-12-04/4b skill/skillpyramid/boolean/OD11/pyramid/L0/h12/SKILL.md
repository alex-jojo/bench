---
name: OD-od11-h12
description: |
  The example demonstrates that when none of the three conditions are met, the default promotion (\"No promotion\") is applied. The three conditions are:
---

The example demonstrates that when none of the three conditions are met, the default promotion ("No promotion") is applied. The three conditions are:

1. **a (first order)** → "Double points"  
2. **b (member) and c (app)** → "CNY 20 off"  
3. **d (subtotal ≥200) and e (store brand) and f (Saturday/Sunday)** → "Free shipping"  

In the given case, the order has:  
- `a = false` (not first order)  
- `b = true` (member), `c = false` (not via app)  
- `d = false` (subtotal <200), `e = false` (third-party brands), `f = true` (Saturday)  

None of the conditions are triggered, so the default applies.  

**Skill:**  
If the three conditions (a, b+c, d+e+f) are not met, the default promotion is **"No promotion"**.  

**Unresolved Alternative:**  
The structure of the conditions could vary (e.g., condition 2 might be "b or c" instead of "b and c"), but the example confirms that the current conditions lead to "No promotion" when none are satisfied.  

**Instance-Specific Guidance:**  
- Check `a` first. If true, apply "Double points".  
- If `a` is false, check if `b` and `c` are both true. If so, apply "CNY 20 off".  
- If those are false, check if `d`, `e`, and `f` are all true. If so, apply "Free shipping".  
- Otherwise, default to "No promotion".
