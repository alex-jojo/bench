---
name: multi-select-gb01-r07
description: |
  Skill: Gift Box Packing Rules for Profile-28
---

### Skill: Gift Box Packing Rules for Profile-28

**Applicability Rules:**
- **Item `a` (Tea):** Required when `first_order` is true.  
  *Evidence:* Included in the successful box for a first-time customer (`first_order`: true).  
- **Item `b` (Cookies):** Required when `first_order` is true.  
  *Evidence:* Included in the successful box for a first-time customer (`first_order`: true).  
- **Item `e` (Decorative ribbon):** Required when `gift_wrap` is true.  
  *Evidence:* Included in the successful box for an order with `gift_wrap`: true.  
- **Item `f` (Extra cushioning pad):** Required when `gift_wrap` is true.  
  *Evidence:* Included in the successful box for an order with `gift_wrap`: true.  

**Unresolved Uncertainties:**  
- Items `c` (Birthday card), `d` (Tasting sample), `x` (Brand sticker), and `y` (Coaster) are not included in this example. Their inclusion conditions cannot be determined from this single trajectory.  
- The interplay between `first_order` and other attributes (e.g., `member`, `courier`) for items `a` and `b` remains untested.  

**Procedure:**  
1. Pack `a` and `b` if `first_order` is true.  
2. Pack `e` and `f` if `gift_wrap` is true.  
3. Seal the box only after confirming all required items are included and no extras are present.  

**Citations:**  
- Trajectory `R07`: `first_order`: true, `gift_wrap`: true → Box contains `a`, `b`, `e`, `f`.  
- No conflicting evidence in this example.  

**Notes:**  
- This skill applies only to the observed profile (`profile-28`). Other profiles may require adjustments.  
- The absence of `birthday`, `member`, or `courier` attributes in this example does not rule out their potential influence in other cases.
