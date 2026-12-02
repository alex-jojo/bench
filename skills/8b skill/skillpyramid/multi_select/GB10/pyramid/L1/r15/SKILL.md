---
name: multi-select-gb10-r15
description: |
  Gift Box Packing Skill (Profile-06) with conditional item inclusion and gift wrap filtering
---

## Gift Box Packing Skill (Profile-06) with Conditional Item Inclusion and Gift Wrap Filtering

### Applicability Rules
- **a (Tea)**: Included via conditional logic from `conditional-item-inclusion`.
- **b (Cookies)**: Included via conditional logic from `conditional-item-inclusion`.
- **d (Tasting sample)**: Included via conditional logic from `conditional-item-inclusion`.
- **e (Decorative ribbon)**: Excluded when `gift_wrap` is false.
- **f (Extra cushioning pad)**: Included via conditional logic from `conditional-item-inclusion`.
- **x (Brand sticker)**: Excluded when `gift_wrap` is false.
- **y (Coaster)**: Excluded when `gift_wrap` is false.

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: order attributes | provides: conditional item inclusion]
2. If `gift_wrap` is false, remove **e**, **x**, and **y** from the item list.
3. Reserve one call to seal after confirming all required items.

### Verification
- Confirm the final box contains only items from the conditional logic output and excludes **e**, **x**, and **y** when `gift_wrap` is false.
- Ensure no extra items are included beyond the conditional logic and gift wrap filtering.

### Constraints / Guardrails
- Items are included only if their conditions are explicitly met by the `conditional-item-inclusion` skill.
- **e**, **x**, and **y** are excluded when `gift_wrap` is false, even if included by the conditional logic.
- Overlapping conditions do not override individual item rules.
