---
name: multi-select-gb03-r12
description: |
  Gift Packing Skill for Profile-14
---

```markdown
# Gift Packing Skill for Profile-14

## Applicability
- **a (Tea)**: Required when `member` is true and `first_order` is true.  
- **b (Cookies)**: Required when `member` is true and `first_order` is true.  
- **d (Tasting sample)**: Required when `gift_wrap` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **f (Extra cushioning pad)**: Never required (no evidence in this profile).  
- **x (Brand sticker)**: Never required (no evidence in this profile).  
- **y (Coaster)**: Never required (no evidence in this profile).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `e` based on the order attributes:  
   - `member` and `first_order` true → include `a` and `b`.  
   - `gift_wrap` true → include `d` and `e`.  
2. **Seal** the box only after confirming it contains exactly one unit of each required item.  

## Unresolved Uncertainty
- **x, y, f**: No evidence in this profile to confirm their inclusion or exclusion.  
- **c**: Excluded due to `birthday` being false, but no rule explicitly prohibits it in other profiles.  
- **d and e**: May depend on `gift_wrap` being true, but no other attributes are explicitly tied to them in this profile.  
```
