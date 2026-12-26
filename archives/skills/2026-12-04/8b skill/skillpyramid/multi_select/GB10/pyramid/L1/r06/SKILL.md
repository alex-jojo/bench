---
name: multi-select-gb10-r06
description: |
  Gift Packing Skill (Profile-24) with conditional item inclusion delegation
---

# Gift Packing Skill (Profile-24)

## Applicability Rules
- **Items**: Determined by [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item selection]

## Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item selection]
2. **Pack** items based on the conditional-item-inclusion skill's output.
3. **Seal** the box only after confirming the box contains exactly the required items.

## Unresolved Uncertainty
- **c (Birthday card)**: Could be required when `birthday` is true, but no evidence in R06 (since `birthday` was false).
- **e, x, y**: No attributes in R06 establish their inclusion or exclusion. Alternative rules may exist but are untested.
