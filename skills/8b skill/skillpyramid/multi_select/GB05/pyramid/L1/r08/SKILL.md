---
name: multi-select-gb05-r08
description: |
  Skill: Gift Packing Policy for Profile-28 with conditional item packing
---

### Skill: Gift Packing Policy for Profile-28  
**Applicability Rules:**  
- **Item d (Tasting sample):** Required if `gift_wrap` is true.  
- **Item b (Cookies):** Required if `first_order` is true.  
- **Item e (Decorative ribbon):** Required if `gift_wrap` is true.  
- **Item f (Extra cushioning pad):** Required if `courier` is true.  
- **Item a (Tea):** Required if `first_order` is true (tentative, based on single example).  
- **Item c (Birthday card):** Not required if `birthday` is false (confirmed by absence in this case).  
- **Item x (Brand sticker):** Untested; may depend on `member` or other attributes (uncertain).  
- **Item y (Coaster):** Untested; not included in this case but could depend on `courier` or `gift_wrap` (uncertain).  

**Procedure:**  
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: gift_wrap, first_order, courier, birthday, member are evaluated | provides: conditional item inclusion]  
2. Pack **d**, **b**, **e**, **f**, and **a** if `gift_wrap`, `first_order`, and `courier` are true.  
3. Seal the box only after confirming all required items are included (no extra or missing items).  

**Unresolved Uncertainty:**  
- **Item a (Tea):** Its inclusion in this case may depend on `first_order`, but no other examples exist to confirm.  
- **Items x and y:** No evidence rules out their inclusion based on `member` or `courier`, but they were not used in this trajectory.  
- **Item c (Birthday card):** Absent here due to `birthday` being false, but no explicit rule links it to `birthday`.  

**Cited Evidence:**  
- Trajectory **R08** (steps 1–6): Items **d**, **b**, **e**, **f**, and **a** were packed and sealed successfully under `gift_wrap` = true, `first_order` = true, and `courier` = true.  
- No conflicting examples or failed attempts are provided to challenge these rules.
