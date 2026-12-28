---
name: multi-select-gb12-r16
description: |
  When to use multi-select-gb12-r16.
---

# Gift Box Packing Skill

## Applicability
- **a (Tea)**: Required when `first_order` is true.
- **c (Birthday card)**: Required when `birthday` is true.
- **d (Tasting sample)**: Required when `first_order` is true.
- **f (Extra cushioning pad)**: Required when `courier` is true.

## Packing and Sealing Procedure
1. [reuse skill: attribute-based-item-selection-and-sealing | when: first_order is true | provides: item a selection]
2. [reuse skill: attribute-based-item-selection-and-sealing | when: birthday is true | provides: item c selection]
3. [reuse skill: attribute-based-item-selection-and-sealing | when: first_order is true | provides: item d selection]
4. [reuse skill: attribute-based-item-selection-and-sealing | when: courier is true | provides: item f selection]
5. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **Item d (Tasting sample)**: The inclusion is based on `first_order`, but no evidence confirms if it is required in other scenarios (e.g., when `first_order` is false).
- **Item f (Extra cushioning pad)**: The inclusion is based on `courier`, but no evidence confirms if it is required in other scenarios (e.g., when `courier` is false).
- **Item a (Tea)**: The inclusion is based on `first_order`, but no evidence confirms if it is required in other scenarios (e.g., when `first_order` is false).

## Cited Evidence
- **R16**: Failed attempt with `birthday: true`, `first_order: true`, `courier: true`. The sealed box lacked `c` (Birthday card), indicating it is required when `birthday` is true. Items `a`, `d`, and `f` were packed, aligning with `first_order` and `courier` conditions.
