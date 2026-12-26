---
name: multi-select-gb07-r20
description: |
  Gift Packing Skill for Profile-30
---

```markdown
# Gift Packing Skill for Profile-30

## Applicability Rules
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Not required in this profile; no tested condition.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Not required in this profile; no tested condition.  
- **y (Coaster)**: Not required in this profile; no tested condition.  

## Packing and Sealing Procedure
1. **Pack** items based on the order attributes:  
   - If `first_order` is true, pack **a** and **b**.  
   - If `gift_wrap` is true, pack **e**.  
   - If `courier` is true, pack **f**.  
   - If `birthday` is true, pack **c**.  
2. **Seal** the box only when it contains exactly one unit of every required item and no others.  

## Unresolved Uncertainty
- **d (Tasting sample)**, **x (Brand sticker)**, and **y (Coaster)** may have conditions not tested in this profile.  
- The inclusion of **a** and **b** depends on `first_order`, but this rule may not apply universally without further evidence.  
- **c (Birthday card)** is excluded here because `birthday` is false, but its inclusion could depend on other untested factors.  

## Evidence Cited
- **Trajectory R20**: Successful packing of **a**, **b**, **e**, **f** with `first_order`, `gift_wrap`, `courier` true.  
- **Trajectory R20**: Excluded **c**, **d**, **x**, **y** due to `birthday` false and no tested conditions for these items.  
```
