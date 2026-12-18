---
name: multi-select-gb11-r09
description: |
  Gift Box Packing Skill with conditional item inclusion
---

## Gift Box Packing Skill

### Applicability Rules
- **a (Tea)**: Required when `first_order` is true.
- **b (Cookies)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **e (Decorative ribbon)**: Required when `gift_wrap` is true.
- **x (Brand sticker)**: Required when `gift_wrap` is true.

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack a]
2. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: pack b]
3. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: pack c]
4. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack e]
5. [reuse skill: conditional-item-inclusion | when: gift_wrap is true | provides: pack x]
6. **Seal** the box only after confirming all required items are included and no extras are present.

### Unresolved Uncertainty
- **y (Coaster)**: The episode did not include `y` despite `gift_wrap` being true. This could indicate a requirement for `gift_wrap`, but no evidence confirms or rules it out. Further testing is needed.
- **d (Tasting sample)** and **f (Extra cushioning pad)**: No evidence in this trajectory establishes their inclusion conditions. They may be optional or context-dependent beyond the current attributes.

### Cited Evidence
- **Trajectory R09**: The box included `x`, `b`, `e`, `a`, and `d`, but excluded `c` (Birthday card) despite `birthday` being true. Task failure suggests missing required items. Rewards for packing steps were 1, confirming correct inclusion of packed items.
