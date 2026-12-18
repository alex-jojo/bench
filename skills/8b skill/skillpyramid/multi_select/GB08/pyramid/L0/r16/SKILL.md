---
name: multi-select-gb08-r16
description: |
  Skill: Gift Box Packing for Birthday with Gift Wrap
---

### Skill: Gift Box Packing for Birthday with Gift Wrap  
**Applicability Rules:**  
- **Item `c` (Birthday card):** Required if `birthday` is true.  
- **Item `e` (Decorative ribbon):** Required if `gift_wrap` is true.  
- **Items `a` (Tea) and `b` (Cookies):** Always included in the box (no explicit conditions identified).  
- **Items `d`, `f`, `x`, and `y`:** No evidence supports inclusion or exclusion in this case.  

**Procedure:**  
1. Pack `a`, `b`, and `e` for all orders.  
2. If `birthday` is true, pack `c`.  
3. If `gift_wrap` is true, pack `e` (already covered in step 2).  
4. Seal the box only after confirming all required items are included.  

**Unresolved Uncertainty:**  
- The necessity of `a` and `b` is untested (could depend on `member`, `first_order`, or other attributes not observed here).  
- Items `d`, `f`, `x`, and `y` may have conditions tied to unobserved attributes (e.g., `courier`, `first_order`).  
- The failure in **R16** (missing `c`) suggests `c` is required for `birthday` = true, but this must be validated against other profiles.  

**Citations:**  
- **R16:** Task failure indicates `c` was omitted despite `birthday` = true.  
- **R16:** `e` was included when `gift_wrap` = true.  
- **R16:** `a` and `b` were packed regardless of other attributes.
