---
name: multi-select-gb03-r14
description: |
  Gift Packing Skill for Profile-12
---

```markdown
# Gift Packing Skill for Profile-12

## Applicability
- **a (Tea)**: Required when `first_order` is true.  
- **b (Cookies)**: Required when `first_order` is true.  
- **d (Tasting sample)**: Required when `first_order` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Not required when `birthday` is false.  
- **f (Extra cushioning pad)**: Not required in this profile.  
- **x (Brand sticker)**: Not required in this profile.  
- **y (Coaster)**: Not required in this profile.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` if `first_order` is true.  
2. **Pack** item `e` if `gift_wrap` is true.  
3. **Seal** the box only when it contains exactly one unit of each required item (no extras, no unneeded items).  

## Unresolved Uncertainty
- The inclusion of `a`, `b`, and `d` may also depend on `gift_wrap` or `member` attributes, but this profile’s data does not confirm this.  
- `f`, `x`, and `y` could be required in other profiles with different attributes, but this trajectory does not test them.  

## Evidence
- **R14**: Successful seal with items `e`, `a`, `b`, `d` when `gift_wrap`=true and `first_order`=true.  
- **R14**: `c` is excluded when `birthday`=false, ruling out its requirement under that condition.  
```
