---
name: OD-od02-h16
description: |
  **Provisional Skill for Instance H16**
---

**Provisional Skill for Instance H16**  
- **Observations**:  
  - **a (first order)** and **d (subtotal ≥ CNY 200)** are both true.  
  - **b (membership)** is false (customer is a "Regular customer").  
  - **c (app)** and **f (weekend)** are false.  
  - **e (store-brand item)** is false.  

- **Condition Mapping**:  
  - **Condition 1**: `a AND d` → **Double points** (applies here).  
  - **Condition 2**: `b AND e` → **CNY 20 off** (ruled out by false b and e).  
  - **Condition 3**: `c OR f` → **Free shipping** (ruled out by false c and f).  

- **Conclusion**:  
  The promotion **"Double points"** is triggered when the order is the customer’s first (**a**) **and** the subtotal meets the threshold (**d**). Other conditions (e.g., membership, app usage, weekend) are irrelevant here.  

- **Unresolved Alternatives**:  
  The exact structure of the three conditions (e.g., whether `a AND d` is the first condition) is inferred from this case. Future cases must verify if this logic holds.  

**Instance-Specific Guidance**:  
Check for **a (first order)** and **d (subtotal ≥ CNY 200)** first. If both are true, apply **Double points**. Otherwise, proceed to evaluate other conditions.
