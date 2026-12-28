---
name: multi-select-gb01-r02
description: |
  Provisional Skill: Gift Packing for Order Profile with Birthday and First Order
---

```markdown
# Provisional Skill: Gift Packing for Order Profile with Birthday and First Order

## Applicability
- **c (Birthday card)**: Required when `birthday` is true.  
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **f (Extra cushioning pad)**: Required when `first_order` is true.  
- **d (Tasting sample)**: Not required under any tested conditions.  
- **e (Decorative ribbon)**: Not required under any tested conditions.  
- **x (Brand sticker)**: Not required under any tested conditions.  
- **y (Coaster)**: Not required under any tested conditions.  

## Packing and Sealing Procedure
1. **Pack** items `c`, `a`, `b`, and `f` if the order has `birthday: true` and `first_order: true`.  
2. **Seal** the box only after confirming the box contains exactly one unit of each required item and no extras.  

## Unresolved Uncertainty
- **d, e, x, y**: No tested conditions link these items to the order attributes in this profile.  
- **a, b, f**: While included in this profile, their inclusion might depend on additional attributes (e.g., `courier: true`) in other cases.  
- **c**: Confirmed by `birthday: true`, but no evidence rules out other conditions (e.g., `member: true`).  

## Evidence Cited
- **R02**: Successful packing of `c`, `b`, `f`, `a` under `birthday: true`, `first_order: true`, `courier: true`.  
- **No evidence** supports inclusion of `d`, `e`, `x`, or `y` in this profile.  
```
