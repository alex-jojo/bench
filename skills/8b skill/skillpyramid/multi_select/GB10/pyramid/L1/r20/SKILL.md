---
name: multi-select-gb10-r20
description: |
  Gift Packing Skill with Conditional Item Inclusion
---

# Gift Packing Skill

## Applicability Rules
[reuse skill: conditional-item-inclusion | when: evaluating conditional item requirements | provides: attribute-based item selection]

## Packing & Sealing Procedure
1. Use the conditional-item-inclusion skill to determine required items based on order attributes.
2. Pack `x` (Brand sticker) and `y` (Coaster) first, as they are consistently required across all scenarios.
3. Add additional items from the conditional-item-inclusion output that are not already included.
4. Seal the box only after confirming all required items are included and no extras are present.  

## Unresolved Uncertainty
- **Item `b` (Cookies)**: The evidence does not confirm whether `gift_wrap` is the sole condition for inclusion. A trajectory with `gift_wrap` false but `b` included could contradict this rule.  
- **Item `f` (Extra cushioning pad)**: The failure in `R20` (where `courier` was false) suggests `f` might not always be required, but no explicit example rules it out.  
- **Item `x` (Brand sticker)**: No conflicting evidence exists, but its "always required" status could depend on untested conditions like `member` or `first_order`.  

## Cited Evidence
- **Trajectory R20**: Failed due to inclusion of `c` (birthday card) when `birthday` was false and `f` (cushioning pad) when `courier` was false. This highlights potential over-inclusion for these items.
