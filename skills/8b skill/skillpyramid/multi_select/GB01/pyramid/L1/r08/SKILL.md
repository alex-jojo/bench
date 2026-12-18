---
name: multi-select-gb01-r08
description: |
  Skill Output with conditional item inclusion delegation
---

### Skill Output

**Skill:**  
- **c (Birthday card):** Required if `birthday` is true.  
- **f (Extra cushioning pad):** Required if `courier` is true.  
- **e (Decorative ribbon):** Required if `gift_wrap` is true.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: birthday, gift_wrap, or courier is true | provides: conditional item inclusion]  
2. Seal when the box contains exactly the required items.  

**Unresolved Uncertainty:**  
- The inclusion of `a` and `b` remains untested and may depend on other attributes.  
- `d`, `x`, and `y` are not governed by this skill and require separate handling.  

**Citations:**  
- Conditional logic for `c`, `e`, and `f` is delegated to the canonical skill `conditional-item-inclusion`.  
- `R08` confirms `c` and `f` are required for `birthday` and `courier`, respectively.  
- `e` is included when `gift_wrap` is true, aligning with the shared pattern.
