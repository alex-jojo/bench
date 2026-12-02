---
name: multi-select-gb10-r02
description: |
  Gift Packing Skill for Profile-02 with conditional item inclusion via shared skill
---

# Gift Packing Skill for Profile-02

## Applicability Rules
[reuse skill: conditional-item-inclusion | when: order attributes are evaluated | provides: conditional item inclusion based on attributes]

## Packing Procedure
1. Evaluate order attributes using the conditional-item-inclusion skill to determine required items.
2. Seal only after confirming all required items are included.

## Unresolved Uncertainty
- The necessity of `a`, `b`, and `d` depends on `member`, `first_order`, and `gift_wrap`, but no alternative scenarios exist to confirm these rules. 
- The exclusion of `y` in R02 may reflect a policy override (e.g., `gift_wrap` false → no coaster), but this is untested without additional examples.
