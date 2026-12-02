---
name: multi-select-gb01-r01
description: |
  Gift Packing Skill for Profile-18
---

```markdown
# Gift Packing Skill for Profile-18

## Applicability
- **a (Tea)**: Required when `member` is true.  
- **b (Cookies)**: Required when `member` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **c (Birthday card)**: Never required (birthday is false).  
- **d (Tasting sample)**: Never required (no attribute links).  
- **e (Decorative ribbon)**: Never required (no attribute links).  
- **x (Brand sticker)**: Never required (no attribute links).  
- **y (Coaster)**: Never required (no attribute links).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` based on `member` and `courier` attributes.  
2. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- The inclusion of `a` (Tea) could also depend on `courier` (true) in this case, but no evidence rules this out.  
- The requirement for `b` (Cookies) might also depend on `first_order` (false), but this is untested.  
- The policy’s fixed rules for `d`, `e`, `x`, and `y` remain unverified due to lack of conflicting evidence.  
```
