---
name: multi-select-gb02-r17
description: |
  Provisional Skill: Gift Packing for Order Profile 28
---

```markdown
# Provisional Skill: Gift Packing for Order Profile 28

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Excluded when `birthday` is false.  
- **d (Tasting sample)**: Untested; may depend on unobserved attributes.  
- **x (Brand sticker)**: Untested; may depend on unobserved attributes.  
- **y (Coaster)**: Untested; may depend on unobserved attributes.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `e`, and `f` if `first_order` and `gift_wrap` are true.  
2. **Seal** when the box contains exactly one unit of each required item (a, b, e, f) and no others.  

## Unresolved Uncertainty
- **d, x, y**: Not included in the successful box, but their inclusion depends on unobserved attributes (e.g., `member`, `courier`) or context-specific rules.  
- **c**: Excluded due to `birthday` being false, but `birthday` could be a conditional requirement for other profiles.  

## Evidence Cited
- **R17**: Successful box includes `a`, `b`, `e`, `f` when `first_order` and `gift_wrap` are true.  
- **R17**: Excluded `c` when `birthday` is false, aligning with the `birthday` attribute's definition.  
```
