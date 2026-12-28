---
name: multi-select-gb05-r11
description: |
  Gift Packing Skill for Profile-09
---

```markdown
# Gift Packing Skill for Profile-09

## Applicability
- **a (Tea)**: Required when `birthday` is true (confirmed by R11).  
- **b (Cookies)**: Required when `gift_wrap` is true (confirmed by R11).  
- **c (Birthday card)**: Required when `birthday` is true (confirmed by R11).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by R11).  
- **d (Tasting sample)**: Never required (not present in R11's sealed box).  
- **f (Extra cushioning pad)**: Never required (not present in R11's sealed box).  
- **x (Brand sticker)**: Never required (not present in R11's sealed box).  
- **y (Coaster)**: Never required (not present in R11's sealed box).  

## Packing and Sealing Procedure
1. **Pack** `c` (Birthday card) if `birthday` is true.  
2. **Pack** `a` (Tea) if `gift_wrap` is true.  
3. **Pack** `b` (Cookies) if `gift_wrap` is true.  
4. **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.  
5. **Seal** the box only after all required items are packed.  

## Unresolved Uncertainty
- **a (Tea)** and **b (Cookies)**: Their inclusion in R11's successful box is untested. They may be required under conditions not specified in the order attributes (e.g., `first_order` or `member`), but no evidence confirms this.  
- **d (Tasting sample)**, **f (Extra cushioning pad)**, **x (Brand sticker)**, and **y (Coaster)**: Not required in this case, but their exclusion could depend on unobserved attributes (e.g., `courier` or `member`).  

## Evidence Constraints
- **c** and **e** are definitively required when `birthday` and `gift_wrap` are true, respectively.  
- **a** and **b** are included in the successful box but not ruled out by attributes; their inclusion may depend on untested factors.  
- **d, f, x, y** are excluded, but their absence does not confirm they are never required.  
```
