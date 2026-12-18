---
name: multi-select-gb02-r13
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion delegation
---

## Gift Packing Skill (Provisional)

### Applicability Rules
- **a (Tea)**: Required if `first_order` is true.
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Required **only if** `birthday` is true.
- **d (Tasting sample)**: Required if `member` is true.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **y (Coaster)**: Never required.

### Packing & Sealing Procedure
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, or member | provides: core conditional item inclusion]
2. Pack **d** if `member` is true.
3. Pack **f** if `courier` is true.
4. Seal only when the box contains exactly the required items (no extras, no omissions).

### Verification
- Confirm that the box contains exactly the items specified by the active attributes.
- Ensure no unneeded items are included (e.g., `x`, `y`) unless explicitly required by the original skill's unique logic.

### Constraints / Guardrails
- Delegates core conditional logic to `conditional-item-inclusion` skill.
- Maintains unique rules for `d` and `f` based on observed patterns.
- Excludes `y` as no examples show its inclusion.
