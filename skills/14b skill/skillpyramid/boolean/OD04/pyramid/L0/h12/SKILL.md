---
name: OD-od04-h12
description: |
  **Skill for Instance H12**
---

**Skill for Instance H12**  
Observations confirm:  
- `e` (store-brand item) and `f` (weekend order) are **true**.  
- `d` (subtotal ≥ CNY 200) is **false** (only CNY 86).  

**Provisional Rule**:  
If an order includes a store-brand item **and** is placed on a weekend (`e AND f`), the promotion is **"Free shipping"**, not "CNY 20 off".  

**Unresolved Alternatives**:  
- No evidence confirms whether `e AND f` directly maps to "Free shipping" or if other conditions (e.g., `a AND b AND c`) might override it.  
- The default "No promotion" remains possible if none of the conditions are met, but `e AND f` is explicitly true here.  

**Instance-Specific Guidance**:  
For future cases with `e AND f`, prioritize "Free shipping" unless contradicted by a higher-priority condition (e.g., `d` being true). The submitted "CNY 20 off" is invalid here.  

**Supporting Trajectory ID**: H12.
