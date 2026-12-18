---
name: multi-select-gb05-r06
description: |
  Skill: Gift Box Packing for Birthday with Gift Wrap
---

### Skill: Gift Box Packing for Birthday with Gift Wrap  
**Applicability Rules:**  
- **c (Birthday card):** Required when `birthday` is true.  
- **e (Decorative ribbon):** Required when `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required when `gift_wrap` is true.  

**Procedure:**  
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: `birthday` is true and `gift_wrap` is true | provides: conditional item inclusion based on attributes]  
2. Seal the box after confirming all required items are included.  

**Cited Evidence:**  
- Trajectory `R06` (steps 1–6): Items `e`, `c`, and `f` were packed and confirmed in the final sealed box for `birthday=true` and `gift_wrap=true`.  
- The shared skill handles item-attribute mappings, ensuring exact requirements are met without additional logic.
