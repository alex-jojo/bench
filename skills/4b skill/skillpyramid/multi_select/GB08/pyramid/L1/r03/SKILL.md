---
name: multi-select-gb08-r03
description: |
  Gift Packing for Profile-06 with courier delivery integration
---

# Gift Packing for Profile-06

## Purpose
Packs items based on courier delivery status and customer attributes.

## When to Use
When courier delivery is true or false, and attributes like first_order, member, or gift_wrap apply.

## Inputs / Expected Context
- Current order attributes (courier, first_order, member, gift_wrap)
- Shelf items a (Tea), b (Cookies), f (Extra cushioning pad), x (Brand sticker), y (Coaster), c (Birthday card), d (Tasting sample), e (Decorative ribbon)

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f] if courier is true.
2. If courier is false, pack x (Brand sticker), f (Extra cushioning pad), a (Tea), y (Coaster), b (Cookies) if member is true and first_order is true.
3. Avoid packing c (Birthday card), d (Tasting sample), or e (Decorative ribbon) unless explicitly required by other attributes (e.g., gift_wrap is true).
4. Seal only when the box contains exactly one unit of each required item and no others.

## Verification
Check that the box contains exactly one unit of each required item with no extras. Confirm task_success by ensuring all required items are packed once and no unneeded items are included.

## Constraints / Guardrails
- Only applicable when courier is true or false as per delivery method.
- Does not handle unresolved cases like e (Decorative ribbon) without explicit attribute links.
- Must follow packing rules for each attribute combination.

## Output
A sealed box containing exactly one unit of each required item based on courier status and customer attributes.
