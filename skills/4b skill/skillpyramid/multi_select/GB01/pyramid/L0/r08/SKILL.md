---
name: multi-select-gb01-r08
description: |
  Skill: Gift Packing for Birthday with Courier Delivery
---

```markdown
# Skill: Gift Packing for Birthday with Courier Delivery

## Applicability
- **a (Tea)**: Required when `birthday` is true.  
- **b (Cookies)**: Required when `birthday` is true.  
- **c (Birthday card)**: Required when `birthday` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **d (Tasting sample)**: Never required.  
- **e (Decorative ribbon)**: Never required.  
- **x (Brand sticker)**: Never required.  
- **y (Coaster)**: Never required.  

## Packing and Sealing Procedure
1. **Pack** items `a`, `b`, `c`, and `f` if `birthday` is true and `courier` is true.  
2. **Seal** the box only after all required items are packed (no extra items).  

## Unresolved Uncertainty
- **Items d, e, x, y**: Not included in this trajectory, but their exclusion may depend on untested conditions (e.g., `gift_wrap` or `member` status).  
- **Items a and b**: Their inclusion is tied to `birthday`, but no evidence confirms this rule in other profiles.  
```
