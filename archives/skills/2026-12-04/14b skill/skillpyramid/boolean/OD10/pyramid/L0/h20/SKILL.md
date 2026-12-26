---
name: OD-od10-h20
description: |
  **Skill for Instance H20**
---

**Skill for Instance H20**  
- **Observations**:  
  - `a` (first order) and `b` (Member) are true, but `d` (subtotal ≥ CNY 200) and `e` (store-brand item) are false.  
  - `f` (weekend) is false (order on Wednesday).  
  - The order channel (`c`) is true (app), but this alone does not trigger a promotion.  

- **Condition Analysis**:  
  - Any promotion requiring `d` (subtotal ≥ CNY 200) or `e` (store-brand item) is ruled out.  
  - No promotion applies if all three conditions (unspecified in this case) are false, defaulting to **"No promotion"**.  

- **Unresolved Alternatives**:  
  - The exact conditions for "Double points" or "CNY 20 off" remain unclear, but they likely require unmet criteria (e.g., higher subtotal, store-brand items).  

**Guidance**: For future cases, prioritize checking `d` and `e` first, as their falsity here directly excludes promotions. If `a`, `b`, and `c` are true but no other conditions are met, "No promotion" is the default.
