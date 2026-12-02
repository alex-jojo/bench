---
name: multi-select-gb04-r13
description: |
  Gift Box Packing Rules (Provisional) with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules (Provisional) with Conditional Item Inclusion

#### Applicability Conditions:
- **a (Tea):** Required via shared skill logic  
- **b (Cookies):** Required via shared skill logic  
- **c (Birthday card):** Required via shared skill logic  
- **f (Extra cushioning pad):** Required via shared skill logic  
- **d (Tasting sample):** Handled by shared skill logic  
- **e (Decorative ribbon):** Handled by shared skill logic  
- **y (Coaster):** Handled by shared skill logic  

#### Packing and Sealing Procedure:
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: attributes are known | provides: required item list]  
2. **Pack** each item from the shared skill's output list  
3. **Seal** only when the box contains exactly the required items (no extras)  

#### Unresolved Uncertainty:
- **d, e, y:** Conditional inclusion logic is now fully delegated to the shared skill  
- **c:** Birthday card inclusion is validated through shared skill's `birthday` condition  

#### Notes:
- This version eliminates redundant conditional checks for `d`, `e`, and `y` by fully delegating to the shared skill  
- Maintains the original workflow structure while ensuring attribute-based inclusion is handled consistently  
- The task failure in R13 was caused by incorrect manual overrides of shared logic; this version avoids such errors
