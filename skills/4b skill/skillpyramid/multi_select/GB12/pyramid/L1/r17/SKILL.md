---
name: multi-select-gb12-r17
description: |
  When to use multi-select-gb12-r17.
---

# Gift Packing Skill for Profile-11

## Applicability
- **a (Tea)**: Required when `birthday` is true (confirmed by R17) and `gift_wrap` is true (confirmed by R17).  
- **b (Cookies)**: Unresolved; may be required based on `member` or `first_order` attributes, but no evidence in R17.  
- **c (Birthday card)**: Always required when `birthday` is true (confirmed by R17).  
- **d (Tasting sample)**: Unresolved; may be required based on `gift_wrap` or `courier` attributes, but no evidence in R17.  
- **e (Decorative ribbon)**: Always required when `gift_wrap` is true (confirmed by R17).  
- **f (Extra cushioning pad)**: Never required (no evidence in R17).  
- **x (Brand sticker)**: Never required (no evidence in R17).  
- **y (Coaster)**: Unresolved; may be required based on `member` or `first_order` attributes, but no evidence in R17.  

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: evaluating order attributes | provides: required items and sealing]  
   - This skill determines required items based on order attributes (birthday, member, first_order, gift_wrap, courier) and seals the box when exactly one unit of each required item is packed.  
2. Pack items based on the output of the reuse skill.  
3. Seal the box only when it contains exactly one unit of each required item and no others.  

## Unresolved Uncertainty
- **a (Tea)** and **d (Tasting sample)** may be required based on `member` or `first_order`, but no evidence in R17.  
- **b (Cookies)** and **y (Coaster)** could be required based on `member` or `first_order`, but no evidence in R17.  
- **f (Extra cushioning pad)** and **x (Brand sticker)** are never required (no evidence in R17).  

## Cited Evidence
- **R17**: Confirmed that `c` and `e` are required for `birthday` and `gift_wrap`. Other items (a, b, d) are packed but not tied to attributes.  
- **No conflicting trajectories** provided; rules are based on a single successful episode.
