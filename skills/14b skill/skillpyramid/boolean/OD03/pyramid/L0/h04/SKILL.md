---
name: OD-od03-h04
description: |
  **Provisional Skill for Instance H04**
---

**Provisional Skill for Instance H04**  
If the order was placed through the app **and** the merchandise subtotal is at least CNY 200, apply **"Free shipping"**. This overrides other conditions, as seen in this case where the submitted "Double points" was incorrect.  

**Evidence**:  
- The order was placed via the app (`c = true`).  
- Subtotal is CNY 218 (`d = true`).  
- These facts likely trigger the first condition, assigning **"Free shipping"** instead of "Double points".  

**Unresolved Alternatives**:  
- The exact structure of the three ordered conditions remains unknown. Other combinations (e.g., `a AND e` for "Double points") could also apply but were ruled out by the feedback.  
- The role of `f` (Saturday order) and `e` (store-brand item) in other conditions is untested here.  

**Guidance for Future Cases**:  
Prioritize checking if `c AND d` (app + subtotal ≥ CNY 200) applies first, as this likely maps to "Free shipping". If not, evaluate other conditions involving `a`, `e`, or `f`.
