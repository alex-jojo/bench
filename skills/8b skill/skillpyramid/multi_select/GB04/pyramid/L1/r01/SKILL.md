---
name: multi-select-gb04-r01
description: |
  Gift Box Packing Skill (Provisional) with Conditional Item Inclusion
---

# Gift Box Packing Skill (Provisional) with Conditional Item Inclusion

## Applicability Rules
- **a (Tea)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: first_order or member is true | provides: conditional inclusion logic]
- **b (Cookies)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: first_order or member is true | provides: conditional inclusion logic]
- **c (Birthday card)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: birthday is true | provides: conditional inclusion logic]
- **d (Tasting sample)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: gift_wrap is true | provides: conditional inclusion logic]
- **e (Decorative ribbon)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: gift_wrap is true | provides: conditional inclusion logic]
- **f (Extra cushioning pad)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: courier is true | provides: conditional inclusion logic]
- **x (Brand sticker)**: Handled by higher-level packaging logic
- **y (Coaster)**: [reuse skill: conditional-item-inclusion-based-on-attributes | when: courier is true | provides: conditional inclusion logic]

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional logic]
2. Pack **x (Brand sticker)** using higher-level rules
3. Seal only after confirming all required items are included

## Unresolved Uncertainty
- **x (Brand sticker)**: Inclusion conditions not specified in this skill

## Cited Evidence
- Trajectory **R01**: `birthday` = true, `first_order` = true, `courier` = true. Final box included **c, b, y, f, d, a** but task success was false.
- **d** and **y** were packed but not rewarded, indicating potential unneeded inclusion.
