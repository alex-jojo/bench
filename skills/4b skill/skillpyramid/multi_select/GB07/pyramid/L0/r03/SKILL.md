---
name: multi-select-gb07-r03
description: |
  Skill: Gift Packing Based on Order Attributes
---

```markdown
# Skill: Gift Packing Based on Order Attributes

## Applicability
- **a (Tea)**: Required when `first_order` is true and `courier` is true.  
- **b (Cookies)**: Required when `first_order` is true and `courier` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Unresolved; not included in this case despite `birthday` being true. Could require `gift_wrap` or other attributes.  
- **d (Tasting sample)**: Never required (not included in this case).  
- **e (Decorative ribbon)**: Never required (not included in this case).  
- **x (Brand sticker)**: Never required (not included in this case).  
- **y (Coaster)**: Never required (not included in this case).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` if `first_order` is true and `courier` is true.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item and no extras.  

## Unresolved Uncertainty
- The inclusion of `c` (Birthday card) is untested. It may depend on `gift_wrap` or other attributes not observed in this case.  
- The requirement for `f` (cushioning pad) is based on `courier` being true, but this could also depend on other factors.  
- Items `d`, `e`, `x`, and `y` are never required in this profile, but this may not hold for other scenarios.  

## Evidence
- **R03**: Successful box includes `a`, `b`, `f` with `first_order` = true, `courier` = true.  
- **R03**: `c` is not included despite `birthday` = true, suggesting it may require `gift_wrap` (which is false here).  
```
