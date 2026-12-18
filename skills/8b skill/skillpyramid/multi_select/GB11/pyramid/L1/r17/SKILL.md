---
name: multi-select-gb11-r17
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
  *Evidence*: In R17 (`birthday`: true), `c` was packed (step 2) and rewarded (reward: 1). The sealed box included `c`, but the task failed, suggesting it may be required for birthdays.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: Include birthday card]  
2. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is false | provides: Exclude decorative ribbon]  
3. [reuse skill: conditional-item-inclusion | when: `first_order` is true | provides: Include tea]  
4. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: Include brand sticker]  
5. Seal only when the box contains exactly the required items (confirmed by reward system).  

## Unresolved Uncertainty
- **b (Cookies)**: May be required for non-member customers (`member`: false) or first orders (`first_order`: false).  
- **d (Tasting sample)**: Could be optional for non-gift-wrap orders, but R17's failed task suggests it may not be required.  
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (untested).  
- **x (Brand sticker)** and **y (Coaster)**: No evidence in R17 to determine conditions.  

## Cited Observations
- **R17**: Task failed with box `["b", "c", "a", "d"]` (step 5). `c` was rewarded, but `d` was not.  
- **R17**: `gift_wrap` was false, and `e` was not packed.
