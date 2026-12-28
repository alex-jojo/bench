---
name: multi-select-gb05-r02
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `courier` is true.  
- **e (Decorative ribbon)**: Required when `birthday` is true.  
- **f (Extra cushioning pad)**: Unresolved; no evidence from this profile.  
- **x (Brand sticker)**: Unresolved; no evidence from this profile.  
- **y (Coaster)**: Unresolved; no evidence from this profile.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, `d`, and `e` based on the order attributes.  
2. **Seal** the box only when it contains exactly one unit of each required item.  

## Unresolved Uncertainties
- **f**, **x**, and **y** may be required under different conditions not observed in this profile.  
- The inclusion of `d` (Tasting sample) depends on `courier` being true, but this is untested in other profiles.  
- The inclusion of `e` (Decorative ribbon) is tied to `birthday`, but this could vary with other attributes.  

## Evidence Cited
- **R02**: Successful packing of `e`, `c`, `b`, `d`, and `a` under `birthday: true`, `first_order: true`, `courier: true`.  
- **R02**: No evidence for `f`, `x`, or `y` in the final box.  
```
