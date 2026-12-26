---
name: multi-select-gb04-r02
description: |
  Gift Packing Skill with conditional item inclusion
---

# Gift Packing Skill

## Applicability Rules
[reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional item inclusion]

## Packing & Sealing Procedure
1. **Invoke** the conditional item inclusion logic to determine required items based on order attributes.
2. **Pack** items as determined by the conditional logic.
3. **Seal** only when the box contains exactly the required items and no others.

## Unresolved Uncertainty
- **d (Tasting sample):** Requires additional testing with `member` false
- **e (Decorative ribbon):** Conditional logic handled in higher-level skills
- **x (Brand sticker):** Conditional logic handled in higher-level skills
- **y (Coaster):** Conditional logic handled in higher-level skills

## Cited Observations
- **R02:** Task failure due to inclusion of **c** (birthday card) when `birthday` was false and **a** (Tea) when `first_order` was false
