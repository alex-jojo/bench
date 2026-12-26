---
name: multi-select-gb08-r16
description: |
  Packs items for courier delivery and handles birthday/gift_wrap conditions using reusable skills.
---

# Gift Packing for Courier and Special Orders

## Purpose
Packs items for courier delivery and adds birthday/gift_wrap accessories using reusable operations.

## When to Use
- When courier delivery is true
- When birthday is true
- When gift_wrap is true
- For first_order or member status (conditional)

## Inputs / Expected Context
- Current order attributes (birthday, courier, gift_wrap, first_order, member)
- Available shelf items

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]
2. If birthday is true, pack c (Birthday card)
3. If gift_wrap is true, pack e (Decorative ribbon)
4. For first_order or member status, consider a (Tea) or b (Cookies) (conditional)
5. Seal the box only after confirming all required items are present (one unit each) and no extras.

## Verification
- Box contains exactly one unit of each required item
- No unneeded items (d, x, y) unless conditionally required
- Sealing occurs only after full confirmation

## Constraints / Guardrails
- Courier handling is exclusive to pack-courier-items
- Birthday and gift_wrap requirements are additive
- Conditional items (a, b) require explicit validation
- No removal of already packed items

## Output
Sealed box with required items based on order attributes and delivery method
