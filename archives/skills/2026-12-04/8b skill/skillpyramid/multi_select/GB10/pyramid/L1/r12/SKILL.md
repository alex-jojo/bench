---
name: multi-select-gb10-r12
description: |
  Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion
---

### Skill: Gift Box Packing Rules Based on Order Attributes with Conditional Item Inclusion

**Applicability Rules:**
- **Item `f` (Extra cushioning pad):** Required **if** `courier` is true.  
  *Evidence:* In trajectory R12, `courier` was true, and `f` was included in the sealed box.  
- **Item `c` (Birthday card):** Required **if** `birthday` is true.  
  *Evidence:* Logical association between `birthday` and `c`, confirmed by exclusion when `birthday` was false.  
- **Item `e` (Decorative ribbon):** Required **if** `gift_wrap` is true.  
  *Evidence:* Logical association between `gift_wrap` and `e`, confirmed by exclusion when `gift_wrap` was false.  
- **Items `a` (Tea) and `b` (Cookies):** Always required.  
  *Evidence:* Included in R12, with no conflicting evidence.  

**Procedure:**  
1. [reuse skill: conditional-item-inclusion | when: courier, birthday, gift_wrap | provides: conditional item inclusion]  
2. Pack `a` and `b` unconditionally.  
3. Seal the box only after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The inclusion of `a` and `b` may depend on attributes not observed (e.g., `member`, `first_order`).  
- Rules for `x` (Brand sticker) and `y` (Coaster) are not determined in this example.  
- No evidence confirms or denies whether `d` (Tasting sample) is required under any condition.  

**Citations:**  
- Trajectory R12: `courier` = true → `f` included; `birthday` = false → `c` excluded; `gift_wrap` = false → `e` excluded.
