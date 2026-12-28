---
name: multi-select-gb02-r14
description: |
  Gift Packing Skill for Profile-23
---

```markdown
# Gift Packing Skill for Profile-23

## Applicability
- **a (Tea)**: Required when `first_order` is true and `member` is true.  
- **b (Cookies)**: Required when `first_order` is true and `member` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **d (Tasting sample)**: Required when `first_order` is true and `member` is true.  
- **f (Extra cushioning pad)**: Required when `first_order` is true and `member` is true.  
- **e (Decorative ribbon)**: Never required.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `d`, and `f` if `first_order` and `member` are true.  
2. **Pack** item `c` if `birthday` is true.  
3. **Seal** the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- The inclusion of `a`, `b`, `d`, and `f` depends on `first_order` and `member`, but this rule is untested in cases where `member` is false.  
- The policy may require additional items (e.g., `e`, `x`, `y`) in other scenarios not covered by this profile.  

## Cited Evidence
- **R14**: Success with `c`, `b`, `d`, `a`, `f` when `birthday`=true, `first_order`=true, `member`=true.  
- **R14**: No evidence for `e`, `x`, or `y` in successful boxes.  
```
