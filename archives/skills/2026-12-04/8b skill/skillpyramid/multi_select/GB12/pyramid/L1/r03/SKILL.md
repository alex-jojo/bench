---
name: multi-select-gb12-r03
description: |
  Gift Box Packing Skill (Provisional)
---

```markdown
# Gift Box Packing Skill (Provisional)

## Applicability Rules
[reuse skill: conditional-item-inclusion-based-on-order-attributes | when: first_order: true, gift_wrap: false | provides: required items for gift box]

## Packing & Sealing Procedure
1. Pack all items returned by the conditional item inclusion logic.
2. Seal the box after confirming exact item counts match the required attributes.

## Unresolved Uncertainty
- The inclusion of `e` (Decorative ribbon) when `gift_wrap` is false contradicts the task success, suggesting it may be an error in the conditional logic.
- The failure of this attempt does not definitively rule out the inclusion of `b`, `f`, `a`, or `d` for `first_order`: true.
- `x` and `y` have no observed inclusion in this profile, so their conditions remain untested.

## Constraints / Guardrails
- Only items identified by the conditional item inclusion logic should be packed.
- This skill does not handle `courier`-specific requirements, which are managed by higher-level skills.
