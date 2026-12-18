---
name: multi-select-gb01-r15
description: |
  Gift Box Packing Skill with Conditional Item Inclusion
---

# Gift Box Packing Skill

## Applicability Rules
- **a (Tea)**: Required when `gift_wrap` is false and `courier` is true.  
- **b (Cookies)**: Required when `gift_wrap` is false and `courier` is true.  
- **d (Tasting sample)**: Not required when `gift_wrap` is false and `courier` is true.  
- **x (Brand sticker)**: May depend on `member` or `first_order` attributes.  
- **y (Coaster)**: Never required in observed cases.  

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: `birthday` is true | provides: birthday card inclusion]
2. [reuse skill: conditional-item-inclusion | when: `gift_wrap` is true | provides: decorative ribbon inclusion]
3. [reuse skill: conditional-item-inclusion | when: `courier` is true | provides: extra cushioning pad inclusion]
4. Use `pack("b")` when `gift_wrap` is false and `courier` is true.  
5. Avoid `pack("d")` in scenarios where `gift_wrap` is false and `courier` is true.  
6. Reserve `seal()` only after confirming all required items are included and no extras.  

## Unresolved Uncertainty
- **x (Brand sticker)**: May depend on `member` or `first_order`, but no observed cases.  
- **y (Coaster)**: Never required in observed cases (no evidence).  

## Cited Evidence
- **R15**: Task failed due to inclusion of `d` (reward 0) and absence of `e`/`x`.  
- **Observations**: Rewards for `b`, `f`, and `a` suggest their inclusion is valid under these conditions.
