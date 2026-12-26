---
name: multi-select-gb08-r02
description: |
  When to use multi-select-gb08-r02.
---

# Gift Packing for First Order with Courier Delivery

## Purpose
Provides a reusable operation to pack essential items for courier delivery when first_order is true.

## When to Use
- When courier delivery is true
- When first_order is true
- When the task requires packing items a (Tea), b (Cookies), and f (Extra cushioning pad)

## Inputs / Expected Context
- Current order attributes including courier, first_order, and birthday status

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]
2. Seal the box once all required items are packed (no additional items)

## Verification
Check that the box contains exactly one unit of a, b, and f with no extras.

## Constraints / Guardrails
- Only applicable when courier is true
- Does not handle other conditions like birthday or first_order
- Items cannot be removed once packed

## Output
A sealed box containing one unit each of a (Tea), b (Cookies), and f (Extra cushioning pad)
