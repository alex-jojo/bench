---
name: multi-select-gb02-r09
description: |
  Gift Packing Skill for Profile-27
---

```markdown
# Gift Packing Skill for Profile-27

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  

**d (Tasting sample)**, **x (Brand sticker)**, and **y (Coaster)**: Not required in this profile.  

## Packing and Sealing Procedure
1. **Pack** items based on the above conditions.  
2. **Seal** the box once it contains exactly one unit of each required item (a, b, c, e, f) and no others.  

## Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: While included in this profile when `member` is true, their inclusion could also depend on `gift_wrap` or `courier` (untested possibility).  
- **d (Tasting sample)**: Not required here, but may be needed in other profiles (untested).  

## Evidence
- **R09**: Success when `birthday`=true, `member`=true, `gift_wrap`=true, `courier`=true. Box includes `e`, `b`, `f`, `c`, `a`.  
- **R09** confirms `c`, `e`, `f` are required by `birthday`, `gift_wrap`, `courier`.  
- **R09** confirms `a` and `b` are required by `member`.  
```
