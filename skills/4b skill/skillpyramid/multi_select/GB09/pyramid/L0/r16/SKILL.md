---
name: multi-select-gb09-r16
description: |
  Skill: Pack and Seal for First Order (No Gift Wrap)
---

```markdown
# Skill: Pack and Seal for First Order (No Gift Wrap)
## Applicability
- **a (Tea)**: Always required when `first_order` is true.  
- **b (Cookies)**: Always required when `first_order` is true.  
- **f (Extra cushioning pad)**: Always required when `first_order` is true.  
- **x (Brand sticker)**: Always required when `first_order` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **d (Tasting sample)**: Unresolved (may depend on `gift_wrap` or `member`, but no evidence confirms this).  
- **e (Decorative ribbon)**: Untested (not included in successful boxes when `gift_wrap` is false).  
- **y (Coaster)**: Untested (not included in successful boxes when `gift_wrap` is false).  

## Packing and Sealing Procedure
1. **Pack** `a`, `b`, `f`, and `x` (required for `first_order`).  
2. **Seal** the box after confirming exactly one unit of each required item.  

## Unresolved Uncertainty
- **d (Tasting sample)**: No evidence confirms its inclusion or exclusion.  
- **e (Decorative ribbon)** and **y (Coaster)**: Not required when `gift_wrap` is false (as in this case), but this rule is untested in other profiles.  

## Evidence
- **R16**: Failed due to inclusion of `e` and `y` (unneeded items) when `gift_wrap` was false. Successful boxes for `first_order` without `gift_wrap` exclude these.  
- **Policy**: Items are required based on `first_order` (a, b, f, x) and not `birthday` (c excluded).  
```
