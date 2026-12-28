---
name: multi-select-gb11-r03
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Never required.  
- **b (Cookies)**: Never required.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Never required.  
- **x (Brand sticker)**: Untested; may be required under unobserved conditions.  
- **y (Coaster)**: Required when `gift_wrap` is true.  

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `e` (Decorative ribbon) and `y` (Coaster) if `gift_wrap` is true.  
3. **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **x (Brand sticker)**: Not observed in any successful sealed box, but its inclusion could depend on untested conditions (e.g., courier delivery or member status).  
- **a, b, d, f**: Never included in successful sealed boxes, but their presence in failed attempts suggests they are unneeded under the observed profile.  

## Key Evidence
- **R03**: Failed due to inclusion of unneeded items (`a`, `b`, `d`) despite correct inclusion of `c`, `e`, and `y`.  
- **Policy**: Items are required based on attributes (`birthday`, `gift_wrap`), not on item names.  
```
