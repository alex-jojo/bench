---
name: multi-select-gb04-r08
description: |
  Provisional Skill: Gift Box Packing for Order Profile-09
---

```markdown
# Provisional Skill: Gift Box Packing for Order Profile-09

## Applicability
- **a (Tea)**: Required when `birthday` is true and `gift_wrap` is true (confirmed in R08).  
- **b (Cookies)**: Required when `birthday` is true and `gift_wrap` is true (confirmed in R08).  
- **c (Birthday card)**: Required when `birthday` is true (confirmed in R08).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed in R08).  
- **d (Tasting sample)**: Not required in this case (R08).  
- **f (Extra cushioning pad)**: Not required in this case (R08).  
- **x (Brand sticker)**: Not required in this case (R08).  
- **y (Coaster)**: Not required in this case (R08).  

## Packing and Sealing Procedure
1. **Pack** items **a, b, c, e** based on the conditions above.  
2. **Seal** the box once all required items are packed (no extra items allowed).  

## Unresolved Uncertainty
- **d, f, x, y** may be required in other scenarios not covered by this single example (R08).  
- The inclusion of **a, b** depends on both `birthday` and `gift_wrap` being true, but this is untested in other profiles.  
- **e** is required when `gift_wrap` is true, but this is not confirmed for other attributes (e.g., `member` or `courier`).  
```
