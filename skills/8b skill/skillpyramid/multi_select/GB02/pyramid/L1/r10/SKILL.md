---
name: multi-select-gb02-r10
description: |
  Gift Packing Skill (Provisional) with Tea and Cookies Base
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required **if** `birthday` is true.  
  *Evidence*: Trajectory R10 failed due to absence of `c` when `birthday` was true.  
- **f (Extra cushioning pad)**: Required **if** `courier` is true.  
  *Evidence*: Trajectory R10 included `f` when `courier` was true.  
- **y (Coaster)**: Required **if** `courier` is true **or** `first_order` is true.  
  *Evidence*: Trajectory R10 included `y` when both `courier` and `first_order` were true.  

## Packing & Sealing Procedure
1. [reuse skill: always-pack-tea-and-cookies | when: base requirement | provides: Tea (a) and Cookies (b)]  
2. **Pack** `c` if `birthday` is true.  
3. **Pack** `f` if `courier` is true.  
4. **Pack** `y` if `courier` or `first_order` is true.  
5. **Seal** only after confirming all required items are included (no extras, no omissions).  

## Unresolved Uncertainty
- **e**, **d**, **x**: No clear pattern in R10.  
- **Untested Possibility**: `gift_wrap` might influence inclusion of `e` (ribbon) or `x` (brand sticker).  
- **Evidence Rules Out**: `gift_wrap` false in R10, so `e` and `x` were not required in this case.  

## Cited Observations
- **R10**: Task failed due to missing `c` (Birthday card) despite `birthday` being true.  
- **R10**: `f` and `y` were included when `courier` and `first_order` were true.
