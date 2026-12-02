---
name: multi-select-gb10-r07
description: |
  Gift Box Packing Skill with Conditional Item Inclusion
---

# Gift Box Packing Skill

## Applicability Rules
- **c (Birthday card)**: Required when `birthday` is true.  
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.  
- **f (Extra cushioning pad)**: Required when `courier` is true.  
- **x (Brand sticker)**: Required when `first_order` is true.  

## Packing Procedure
1. [reuse skill: conditional-item-inclusion | when: attributes are evaluated | provides: conditional item selection]
2. Pack all items returned by the conditional-item-inclusion skill.
3. Seal the box after confirming all required items are included.  

## Unresolved Uncertainty
- **a (Tea)**: Not required in this case, but its inclusion may depend on unobserved conditions.  
- **b (Cookies)**: Included but not explicitly tied to any attribute.  
- **d (Tasting sample)**: Never included; no rule established.  
- **y (Coaster)**: Never included; no rule established.  

## Key Constraints
- Missing `e` in R07 directly caused task failure, confirming its requirement for `gift_wrap`.  
- No evidence rules out `a` or `b` as optional items.
