---
name: multi-select-gb06-r02
description: |
  Gift Box Packing Skill (Provisional) with reused gift wrapping rule for decorative ribbon
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **e (Decorative ribbon):** [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: inclusion of e]  
  *Evidence:* Trajectory R02 (step 1-4) includes `e` in a successful sealed box with `gift_wrap` = true.  
- **d (Tasting sample):** Required when `first_order` is true.  
  *Evidence:* Trajectory R02 (step 3) includes `d` in a successful sealed box with `first_order` = true.  
- **a (Tea) & b (Cookies):** Included in this case when `gift_wrap` is true, but **untested**.  
  *Uncertainty:* No other examples confirm or refute this pattern.  
- **c (Birthday card):** Not included when `birthday` is false.  
  *Evidence:* Trajectory R02 (successful box lacks `c` with `birthday` = false).  
- **x (Brand sticker) & y (Coaster):** Not included in this case; **untested**.  

## Packing & Sealing Procedure
1. [reuse skill: gift-wrap-decorative-ribbon | when: gift_wrap is true | provides: inclusion of e]  
2. Pack `d` if `first_order` is true.  
3. Pack `a` and `b` if `gift_wrap` is true (tentative rule).  
4. Seal the box only after confirming all required items are included.  

## Unresolved Uncertainty
- **a & b:** Their inclusion depends on `gift_wrap`, but this is untested.  
- **x & y:** No evidence confirms their conditions.  
- **c:** Requires validation with `birthday` = true.
