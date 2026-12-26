---
name: multi-select-gb02-r01
description: |
  Gift Packing Skill for Profile-13 with Tea/Cookies Base
---

```markdown
# Gift Packing Skill for Profile-13

## Applicability Rules
- **c (Birthday card)**: Required if `birthday` is true (confirmed by R01's failed task; correct box likely included this item).
- **e (Decorative ribbon)**: Required if `gift_wrap` is true (R01 included this item, but reward was 0, suggesting it may be optional or misapplied).
- **y (Coaster)**: Required if `first_order` is true (R01 omitted this item, contributing to task failure).
- **d (Tasting sample), f (Extra cushioning pad), x (Brand sticker)**: No evidence in R01; unresolved.

## Packing & Sealing Procedure
[reuse skill: always-pack-tea-and-cookies | when: always pack tea and cookies | provides: unconditionally adds a and b]

1. Pack **c** if `birthday` is true.
2. Pack **e** if `gift_wrap` is true.
3. Pack **y** if `first_order` is true.
4. Avoid packing **x** unless explicitly required (R01 included it but received no reward).
5. Seal only after confirming all required items are included and no extras are present.

## Verification
- Confirm box contains exactly one unit of "a" (Tea), "b" (Cookies), and other required items.
- No extra items from unneeded categories (e.g., x, d, f).

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit
- The base "a" and "b" inclusion is handled by the reused skill
