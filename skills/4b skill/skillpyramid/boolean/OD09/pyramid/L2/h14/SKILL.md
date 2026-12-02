---
name: OD-od09-h14
description: |
  **Skill:**
---

**Skill:**  
The promotion is determined by checking the following conditions in order:  
1. [reuse skill: double-points-membership-first-condition | when: b = true | provides: "Double points" promotion]  
2. [reuse skill: cny-20-off-first-condition | when: a = true, c = true, d = true | provides: "CNY 20 off" promotion]  
3. **e (store-brand item)** → "Double points"  
4. **f (Saturday/Sunday)** → "Free shipping"  
If none of the conditions are true, the default is "No promotion".  

**Observations:**  
- In the example, **d** is true (subtotal 218 CNY), so "CNY 20 off" is applied.  
- **e** and **f** are also true but are not checked because **d** is the first true condition.  

**Unresolved Alternatives:**  
- The order of conditions (d → e → f) is confirmed by the example, but other permutations (e.g., e → d → f) are not tested.  
- The default ("No promotion") applies only if all three conditions are false.  

**Instance-Specific Guidance:**  
- Always prioritize **a, c, d** (first order, app, subtotal ≥ 200) first.  
- If **a, c, d** are true, apply "CNY 20 off" promotion.  
- The default is "No promotion" when none of the conditions are met.
