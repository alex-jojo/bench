---
name: multi-select-gb11-r17
description: |
  Skill: Gift Box Packing Policy with conditional item inclusion
---

### Skill: Gift Box Packing Policy with Conditional Item Inclusion  
**Applicability Rules:**  
- **Other items:** Delegated to `conditional-item-inclusion` for attribute-based inclusion.  

**Packing & Sealing Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: `e`, `x`]  
2. [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: `f`]  
3. [reuse skill: conditional-item-inclusion | when: `member` is true | provides: `b`, `a`]  
4. [reuse skill: conditional-item-inclusion | when: `first_order` is true | provides: `b`, `d`]  
5. Seal the box **only** when all required items are included and no extras are present.  

**Unresolved Uncertainty:**  
- `y` (Coaster) remains excluded per historical records.  
- No evidence confirms or denies `a`, `b`, or `d` inclusion beyond attribute-based rules.  

**Citations:**  
- Trajectory R17: `birthday` = true, `gift_wrap` = false, and the final box included `a`, `b`, `c`, `d` (but task failed).  
- Rules for `e`, `f`, `x` are now standardized via `conditional-item-inclusion`.
