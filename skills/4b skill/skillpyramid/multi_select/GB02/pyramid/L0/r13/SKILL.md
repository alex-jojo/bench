---
name: multi-select-gb02-r13
description: |
  Gift Packing Skill for Profile-22
---

```markdown
# Gift Packing Skill for Profile-22

## Applicability
- **a (Tea)**: Required when `first_order` is true and `member` is true.  
- **b (Cookies)**: Required when `first_order` is true and `member` is true.  
- **c (Birthday card)**: Never required (evidenced by inclusion in a failed attempt with `birthday: false`).  
- **d (Tasting sample)**: Uncertain; included in a failed attempt but not confirmed by other evidence.  
- **e (Decorative ribbon)**: Never required (not included in any sealed box).  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Uncertain; not included in the sealed box of a successful attempt.  
- **y (Coaster)**: Never required (not included in any sealed box).  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, and `f` if the order has `first_order: true`, `member: true`, and `courier: true`.  
2. **Avoid** packing `c`, `e`, or `y` unless explicitly required by other attributes (e.g., `birthday: true`).  
3. **Seal** only when the box contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **d (Tasting sample)**: May be required in some cases but not confirmed by the provided evidence.  
- **x (Brand sticker)**: May be required for `member: true` but not confirmed in this instance.  
- **d and x** could be required under other untested conditions (e.g., `gift_wrap: true`).  

## Evidence Cited
- **R13**: The sealed box included `a`, `b`, `d`, `f` but excluded `c`, `e`, `x`, `y`. The task failed, indicating `c` is never required and `d` may be unneeded.  
```
