---
name: multi-select-gb03-r14
description: |
  Gift Packing Skill (Provisional)
---

```markdown
# Gift Packing Skill (Provisional)

## Applicability Rules (Based on R14)
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
  *Evidence*: R14's successful box includes `e` when `gift_wrap` is true.  
- **a (Tea)**: Required when `gift_wrap` is true.  
  *Evidence*: R14's box includes `a` with `gift_wrap` true.  
- **b (Cookies)**: Required when `gift_wrap` is true.  
  *Evidence*: R14's box includes `b` with `gift_wrap` true.  
- **d (Tasting sample)**: Required when `gift_wrap` is true **and** `first_order` is true.  
  *Evidence*: R14's box includes `d` with both attributes true.  
- **c (Birthday card)**: Not required when `birthday` is false.  
  *Evidence*: R14's box excludes `c` when `birthday` is false.  
- **f, x, y**: No tested conditions. Unresolved.  

## Packing & Sealing Procedure
1. Pack `e` (decorative ribbon) if `gift_wrap` is true.  
2. Pack `a` (Tea) and `b` (Cookies) if `gift_wrap` is true.  
3. Pack `d` (Tasting sample) only if `gift_wrap` and `first_order` are both true.  
4. Seal the box after confirming all required items are included.  

## Unresolved Uncertainty
- **f (Extra cushioning pad)**: May depend on `courier` or other untested attributes.  
- **x (Brand sticker)**: Could relate to `member` status, but no evidence.  
- **y (Coaster)**: No observed inclusion rules.  
- **c (Birthday card)**: Might be required when `birthday` is true, but untested.  

## Cited Evidence
- **R14**: Successful box includes `e`, `a`, `b`, `d` with `gift_wrap` = true, `first_order` = true, and excludes `c` when `birthday` = false.  
``` 

**Note**: This skill is provisional and derived from a single example. Alternative explanations remain possible for untested items.
