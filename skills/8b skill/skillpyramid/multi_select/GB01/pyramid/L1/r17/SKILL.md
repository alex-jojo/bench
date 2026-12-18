---
name: multi-select-gb01-r17
description: |
  Skill for gift box packing with conditional item inclusion based on order attributes
---

### Skill: Gift Box Packing with Conditional Item Inclusion

**Applicability Rules**  
- **Item c (Birthday card)**: Required **if** `birthday` is true.  
- **Item e (Decorative ribbon)**: Required **if** `gift_wrap` is true.  
- **Item f (Extra cushioning pad)**: Required **if** `gift_wrap` is true.  

**Packing and Sealing Procedure**  
1. [reuse skill: conditional-item-inclusion | when: `birthday`, `gift_wrap`, or `courier` are true | provides: conditional inclusion of items c, e, and f]  
2. Pack items `a` and `b` **only if** `gift_wrap` is true (tentative rule based on observed patterns).  
3. Seal the box once all required items are packed.  

**Unresolved Cases**  
- **Items a and b**: Their inclusion in gift wrapping may depend on additional attributes (e.g., `member`, `first_order`) not tested in the provided data.  
- **Item y (Coaster)**: Not included in observed cases, but no evidence rules it out. It may be required under other conditions (e.g., `courier` or `member`).  

**Citations**  
- Trajectory R17: `birthday` = true, `gift_wrap` = true, and the box included `c`, `e`, `f`, `a`, and `b`.
