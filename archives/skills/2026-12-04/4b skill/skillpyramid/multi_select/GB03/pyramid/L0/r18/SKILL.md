---
name: multi-select-gb03-r18
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Required if `member` is true and `first_order` is true.  
- **b (Cookies)**: Required if `member` is true and `first_order` is true.  
- **d (Tasting sample)**: Required if `courier` is true.  
- **c (Birthday card)**: Never required (confirmed by absence in successful box when `birthday` is false).  
- **e (Decorative ribbon)**: Unresolved; may depend on `gift_wrap` or `birthday`, but no evidence in this case.  
- **f (Extra cushioning pad)**: Unresolved; may depend on `gift_wrap` or `courier`, but no evidence in this case.  
- **x (Brand sticker)**: Never required (absent in successful box).  
- **y (Coaster)**: Unresolved; may depend on `gift_wrap` or `courier`, but no evidence in this case.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `d` based on the conditions above.  
2. **Seal** the box only when it contains exactly one unit of each required item (no extras, no missing items).  

## Unresolved Uncertainties
- **e (Decorative ribbon)**: No evidence links it to `gift_wrap` or `birthday` in this case.  
- **f (Extra cushioning pad)**: No evidence links it to `gift_wrap` or `courier` in this case.  
- **y (Coaster)**: No evidence links it to `gift_wrap` or `courier` in this case.  

## Evidence Cited
- **R18**: Successful box includes `a`, `b`, and `d` under `member=true`, `first_order=true`, and `courier=true`.  
- **R18**: `c`, `e`, `f`, `x`, and `y` are absent, ruling out their inclusion in this profile.  
```
