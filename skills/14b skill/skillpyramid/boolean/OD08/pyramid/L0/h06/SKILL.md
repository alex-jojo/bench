---
name: OD-od08-h06
description: |
  **Provisional Skill for Instance H06**
---

**Provisional Skill for Instance H06**  
If the merchandise subtotal is ≥ CNY 200 **and** the order includes a store-brand item, apply "Free shipping".  

**Evidence**:  
- Trajectory H06 confirms this combination (d: 218 CNY subtotal, e: store-brand item) triggers "Free shipping".  
- Other facts (e.g., order day = Saturday, membership status = Regular customer) are irrelevant here, as the first applicable condition (d AND e) was met.  

**Unresolved Alternatives**:  
- Could other conditions (e.g., d AND f) also trigger "Free shipping"? Not ruled out, but this instance supports d AND e as a valid trigger.  
- The default "No promotion" remains possible for cases where none of the three conditions are met.  

**Instance-Specific Guidance**:  
Prioritize checking (d AND e) first. If true, apply "Free shipping". Otherwise, evaluate subsequent conditions.
