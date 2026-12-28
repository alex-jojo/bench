---
name: multi-select-gb11-r20
description: |
  Skill: Gift Box Packing for Member First Order (No Birthday, No Gift Wrap)
---

```markdown
# Skill: Gift Box Packing for Member First Order (No Birthday, No Gift Wrap)

## Applicability
- **a (Tea)**: Required when `member` is true and `first_order` is true.  
- **b (Cookies)**: Required when `member` is true and `first_order` is true.  
- **d (Tasting sample)**: Required when `member` is true and `first_order` is true.  
- **c (Birthday card)**: Never required when `birthday` is false.  
- **e (Decorative ribbon)**: Never required in this profile.  
- **f (Extra cushioning pad)**: Never required in this profile.  
- **x (Brand sticker)**: Unresolved; may depend on other attributes not observed here.  
- **y (Coaster)**: Never required in this profile.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` in any order.  
2. **Seal** the box after exactly one unit of each required item is packed.  

## Unresolved Uncertainty
- **x (Brand sticker)**: No evidence confirms its inclusion or exclusion. It may depend on attributes not observed in this profile (e.g., `gift_wrap` or `courier`).  
- **e, f, y**: No evidence confirms their exclusion. They may be required in other scenarios not observed here.  

## Evidence Cited
- **Trajectory R20**: Successful sealing with `a`, `b`, `d` when `member` is true, `first_order` is true, `birthday` is false, and `gift_wrap` is false.  
- **Policy**: Fixed packing rules; items are required based on attribute combinations.  
```
