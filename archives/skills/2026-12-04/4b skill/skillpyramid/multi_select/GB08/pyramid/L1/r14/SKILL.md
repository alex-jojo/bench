---
name: multi-select-gb08-r14
description: |
  Gift Packing Skill for Profile-20 with courier-specific reuse
---

# Gift Packing Skill for Profile-20

## Applicability
- **a (Tea)**: Not required when `first_order` is true and `courier` is true (untested possibility; evidence from R14 shows inclusion but task failure).
- **b (Cookies)**: Required if `first_order` is true.
- **c (Birthday card)**: Never required when `birthday` is false.
- **d (Tasting sample)**: Required if `courier` is true.
- **e (Decorative ribbon)**: Never required when `gift_wrap` is false.
- **f (Extra cushioning pad)**: Required if `courier` is true.
- **x (Brand sticker)**: Never required when `member` is false.
- **y (Coaster)**: Unresolved; not included in R14 but not ruled out.

## Packing & Sealing Procedure
1. **Pack** items based on order attributes:
   - If `first_order` is true, include **b (Cookies)**.
   - If `courier` is true, [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f].
   - Exclude **c (Birthday card)** when `birthday` is false.
   - Exclude **e (Decorative ribbon)** when `gift_wrap` is false.
   - Exclude **x (Brand sticker)** when `member` is false.
2. **Seal** only after the box contains exactly one unit of each required item and no others.

## Unresolved Uncertainty
- **a (Tea)**: Inclusion in R14 contradicts task success, but no evidence rules it out. May depend on other attributes not tested here.
- **y (Coaster)**: Not included in R14 but not ruled out by attributes. Further examples needed.

## Purpose
Provides a reusable operation to pack items based on order attributes, with specific delegation to courier-specific packing.

## When to Use
When courier delivery is true and the task requires packing items a, b, f, or other attribute-based selections.

## Inputs / Expected Context
- Current order attributes, including courier status, first_order, birthday, gift_wrap, member, and others.

## Workflow
1. Apply attribute-based inclusion/exclusion rules for items.
2. Use [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f] for courier delivery cases.
3. Ensure final box contains exactly one unit of each required item before sealing.

## Verification
Check that the box contains exactly one unit of each required item and no extras. Confirm that all attribute-based conditions are correctly applied.

## Constraints / Guardrails
- Only applicable when courier is true for the reuse reference.
- Does not handle other conditions like birthday or first_order beyond their specified rules.
- Must maintain attribute-based exclusion logic for other items.

## Output
A sealed box containing exactly one unit of each required item, with proper attribute-based selections and courier-specific packing via reuse.
