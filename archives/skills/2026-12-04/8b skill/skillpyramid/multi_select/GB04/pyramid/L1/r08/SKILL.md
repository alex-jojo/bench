---
name: multi-select-gb04-r08
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true (via shared logic).  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true (via shared logic).  
- **a (Tea)** and **b (Cookies)**: Included when `first_order` or `member` is true (via shared logic).  
- **x (Brand sticker)**: Never required (excluded by shared logic).  
- **y (Coaster)**: Never required (excluded by shared logic).  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: conditional item inclusion logic]  
2. Pack `c` if `birthday` is true (via shared logic).  
3. Pack `e` if `gift_wrap` is true (via shared logic).  
4. Seal only when the box contains exactly the required items (no extras).  

## Unresolved Uncertainty
- **a** and **b** inclusion: Handled by shared logic.  
- **x** and **y** exclusion: Confirmed by shared logic's output.
