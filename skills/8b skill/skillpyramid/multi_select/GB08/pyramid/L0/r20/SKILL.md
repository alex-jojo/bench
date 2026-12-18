---
name: multi-select-gb08-r20
description: |
  Skill: Gift Box Packing Rules for Profile-22
---

### Skill: Gift Box Packing Rules for Profile-22  
**Applicability:**  
- **a (Tea):** Required if `first_order` is true **and** `member` is true.  
- **b (Cookies):** Required if `first_order` is true **and** `member` is true.  
- **f (Extra cushioning pad):** Required if `first_order` is true **and** `member` is true.  
- **e (Decorative ribbon):** Never required when `gift_wrap` is false.  
- **y (Coaster):** Never required when `gift_wrap` is false.  
- **c (Birthday card):** Untested; may depend on `birthday` (not applicable in this case).  
- **d (Tasting sample):** Untested; no evidence in this profile.  
- **x (Brand sticker):** Untested; no evidence in this profile.  

**Procedure:**  
1. Pack `a`, `b`, and `f` if `first_order` and `member` are both true.  
2. Skip `e` and `y` if `gift_wrap` is false.  
3. Seal the box only after confirming exactly the required items are included.  

**Unresolved Uncertainty:**  
- The role of `birthday`, `courier`, and `gift_wrap` in other scenarios (e.g., `gift_wrap` true) is untested.  
- Whether `c`, `d`, or `x` are required under different attribute combinations (e.g., `birthday` true) remains unresolved.  

**Cited Evidence:**  
- **R20:** Successful box includes `a`, `b`, and `f` for `first_order` = true, `member` = true, and `gift_wrap` = false.  
- **Excluded items:** `e` and `y` are absent, consistent with `gift_wrap` = false.  

**Note:** This skill applies only to the observed profile (R20). Other profiles may require adjustments.
