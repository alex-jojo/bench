---
name: multi-select-gb10-r05
description: |
  Gift Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Packing Skill (Provisional)

## Applicability Rules
- **a (Tea)**: [reuse skill: conditional-item-inclusion | when: member is true | provides: item inclusion based on member status]
- **b (Cookies)**: [reuse skill: conditional-item-inclusion | when: member is true | provides: item inclusion based on member status]
- **d (Tasting sample)**: [reuse skill: conditional-item-inclusion | when: birthday is true | provides: item inclusion based on birthday status]
- **c (Birthday card)**: [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: item inclusion based on gift wrap status]
- **e (Ribbon), f (Cushioning pad), x (Brand sticker), y (Coaster)**: [reuse skill: conditional-item-inclusion | when: courier is true or first_order is true | provides: item inclusion based on delivery type or first order status]

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: attributes are evaluated | provides: automated item selection]
2. Seal only after confirming all required items are included (no extra units, no missing items).

## Unresolved Uncertainty
- **Birthday card (c)**: No evidence confirms or denies its inclusion when `birthday` is true without `gift_wrap`. 
- **Ribbon (e), Cushioning (f), Brand sticker (x), Coaster (y)**: Dependencies on `gift_wrap`, `courier`, or `first_order` remain untested due to lack of contrasting examples. 
- **Generalization**: Rules derived from R05 may not apply to profiles with differing attributes (e.g., `gift_wrap`: true, `courier`: true).
