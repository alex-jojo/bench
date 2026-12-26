---
name: multi-select-gb01-r14
description: |
  Skill: Gift Box Packing for Birthday with Gift Wrap
---

```markdown
# Skill: Gift Box Packing for Birthday with Gift Wrap

## Applicability
- **a (Tea)**: Required when `birthday` is true and `gift_wrap` is true.  
- **c (Birthday card)**: Always required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **b (Cookies)**: Never required.  
- **d (Tasting sample)**: Never required.  
- **f (Extra cushioning pad)**: Never required.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
3. **Pack** `a` (Tea) if `birthday` is true and `gift_wrap` is true.  
4. **Seal** the box only after confirming exactly one unit of each required item is present.  

## Unresolved Uncertainty
- **a (Tea)**: The inclusion of `a` in R14 (with `birthday` and `gift_wrap` true) may be an error, as no attribute directly links it to the order. Further evidence is needed to confirm its inclusion.  
- **d (Tasting sample)**: No trajectory explicitly includes or excludes it, leaving its applicability unresolved.  
```
