---
name: OD-od05-h10
description: |
  **Skill:**
---

**Skill:**  
If the customer is a first order (a is true), the promotion is **"Double points"**.  

**Evidence:**  
- Observation H10 meets condition **a** (first order) and applies **"Double points"**.  
- The other facts (b, c, d, e, f) are false in this case, so they are not tested here.  

**Unresolved Alternatives:**  
- If **d** (subtotal ≥ CNY 200) is true, the promotion might be **"CNY 20 off"**.  
- If **e** (store-brand item) is true, the promotion might be **"Free shipping"**.  
- The default **"No promotion"** applies only if none of the conditions are met.  

**Instance-Specific Guidance:**  
Check **a** first. If true, apply **"Double points"**. Otherwise, evaluate **d** and **e** in order.  

**Note:** This skill is based on a single example and may not account for all edge cases. Further observations are needed to confirm general rules.
