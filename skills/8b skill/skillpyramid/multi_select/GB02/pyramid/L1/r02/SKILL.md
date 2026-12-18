---
name: multi-select-gb02-r02
description: |
  Gift Box Packing Skill with conditional item inclusion logic
---

# Gift Box Packing Skill (Provisional)

## Applicability Rules
- **e (Decorative ribbon)**: Included via shared conditional logic.
- **f (Extra cushioning pad)**: Included via shared conditional logic.
- **a (Tea)**: Included via shared conditional logic.
- **b (Cookies)**: Included via shared conditional logic.
- **c (Birthday card)**: Included via shared conditional logic.
- **d (Tasting sample), x (Brand sticker), y (Coaster)**: Excluded via shared conditional logic.

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, or member attributes are known | provides: conditional item inclusion logic]
2. **Seal** the box only after including all required items (exactly one unit of each applicable item).

## Unresolved Uncertainty
- No unresolved items; all conditions are delegated to the shared skill.

## Cited Evidence
- **R02**: Successful box contains `e`, `f`, `a`, and `b` under `gift_wrap` (true) and `first_order` (true). `c` is included when `birthday` is true.
