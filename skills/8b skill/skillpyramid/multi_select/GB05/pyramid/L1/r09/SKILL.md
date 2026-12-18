---
name: multi-select-gb05-r09
description: |
  Skill: Gift Box Packing Policy for Birthday Orders with Gift Wrap (reused conditional logic)
---

### Skill: Gift Box Packing Policy for Birthday Orders with Gift Wrap

**Applicability Rules:**
- **c (Birthday card):** Required **if** `birthday` is true.  
- **e (Decorative ribbon):** Required **if** `gift_wrap` is true.  
- **a (Tea) and b (Cookies):** Always included in gift boxes.  
- **d (Tasting sample):** Required **if** `first_order` is true.  
- **f (Extra cushioning pad), x (Brand sticker), y (Coaster):** **Never** required for this profile.  

**Procedure:**  
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: birthday=true, gift_wrap=true, first_order=true | provides: conditional item inclusion]  
2. Seal the box after adding all required items.  

**Unresolved Uncertainty:**  
- **Items f, x, y:** No evidence confirms their inclusion conditions.  
- **Items a and b:** While always included in this profile, their universal applicability across all profiles cannot be confirmed without additional data.  

**Citations:**  
- Trajectory R09 confirms inclusion of "c", "e", "a", "b", and "d" for `birthday=true`, `gift_wrap=true`, `first_order=true`.  
- No evidence rules out alternative conditions for other items.
