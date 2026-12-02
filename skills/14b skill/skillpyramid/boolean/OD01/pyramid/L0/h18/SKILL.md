---
name: OD-od01-h18
description: |
  **Skill for Instance H18**
---

**Skill for Instance H18**  
- **Observations**:  
  - `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are true.  
  - `f` (weekend order) is also true.  
  - `a` (first order), `b` (Member), and `c` (app) are false.  

- **Inference**:  
  The correct promotion is **"Free shipping"** (triggered by `e` AND `f`), not **"CNY 20 off"**. The submitted label was incorrect because the condition for "CNY 20 off" (likely requiring `c` AND `d`) was not met (order via Website, not app).  

- **Unresolved Alternatives**:  
  The exact mapping of conditions to labels remains ambiguous without explicit rules. However, `e` AND `f` likely maps to "Free shipping," while `d` alone may not trigger any promotion unless paired with another fact.  

- **Guidance**:  
  For future cases, prioritize conditions combining `e` (store-brand item) and `f` (weekend) for "Free shipping," and verify if `c` (app) is required for "CNY 20 off."
