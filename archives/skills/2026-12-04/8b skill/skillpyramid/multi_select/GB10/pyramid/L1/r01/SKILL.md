---
name: multi-select-gb10-r01
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion delegation
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: Always required when `gift_wrap` is true (R01: gift_wrap=Yes, included in box).  
- **c (Birthday card)**: Always required when `birthday` is true (R01: birthday=Yes, included in box).  
- **f (Extra cushioning pad)**: Always required when `gift_wrap` is true (R01: gift_wrap=Yes, included in box).  
- **b (Cookies)**: Required if `first_order` is true (R01: first_order=False, included in box; unresolved).  
- **y (Coaster)**: Avoid packing unless `courier` is true (unresolved).  
- **e (Decorative ribbon)**: Absent in R01 despite `gift_wrap`=Yes; could be required or optional.  
- **x (Brand sticker)**: Required if `member` is true (R01: member=False, excluded from box; unresolved).  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item inclusion logic]
2. After delegating to the conditional item inclusion skill, apply specific rules:
   - Explicitly include **b (Cookies)** if `first_order` is true (R01: first_order=False, included in box; unresolved).
   - Avoid packing **y (Coaster)** unless `courier` is true (unresolved).
3. Seal only after confirming the box contains exactly the required items.  

## Unresolved Uncertainty
- **y (Coaster)**: Inclusion in R01 (courier=Yes) may reflect an error or untested rule.  
- **e (Decorative ribbon)**: Absent in R01 despite `gift_wrap`=Yes; could be required or optional.  
- **b (Cookies)**: Included in R01 despite `first_order`=False; may indicate an exception.
