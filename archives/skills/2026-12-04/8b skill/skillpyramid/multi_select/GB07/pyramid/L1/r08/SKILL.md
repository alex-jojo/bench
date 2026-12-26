---
name: multi-select-gb07-r08
description: |
  Gift Packing Skill (Profile-04) with conditional item inclusion
---

# Gift Packing Skill (Profile-04)

## Applicability Rules
- **a (Tea):** Required if `first_order` is true.  
- **b (Cookies):** Required if `first_order` is true.  
- **c (Birthday card):** Required **only if** `birthday` is true.  
- **d (Tasting sample):** Required **if** `gift_wrap` is true.  
- **f (Extra cushioning pad):** Required **if** `courier` is true.  
- **y (Coaster):** Untested; evidence rules out `gift_wrap` or `first_order` as conditions.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a (Tea)]
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b (Cookies)]
3. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c (Birthday card)]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack d (Tasting sample)]
5. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f (Extra cushioning pad)]
6. Avoid packing `y` (Coaster) unless explicitly required by an untested rule.  
7. Seal only after confirming all required items are included and no unneeded items are present.  

## Unresolved Uncertainty
- **d (Tasting sample):** Could be required by `gift_wrap` (untested; no matching profile in records).  
- **f (Extra cushioning pad):** Could be required by `courier` (untested; no matching profile in records).  
- **y (Coaster):** May have an untested condition (e.g., `member` or `courier`).  

## Evidence Cited
- **Trajectory R08:** Task failed due to inclusion of `c` (Birthday card) when `birthday` was false and presence of `y` (Coaster) when `gift_wrap` was false.  
- **Trajectory R08:** Successful inclusion of `a` and `b` aligns with `first_order` being true.
