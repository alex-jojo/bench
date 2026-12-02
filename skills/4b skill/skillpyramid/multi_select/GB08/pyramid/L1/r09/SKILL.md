---
name: multi-select-gb08-r09
description: |
  When to use multi-select-gb08-r09.
---

# Gift Box Packing for Birthday with Gift Wrap and Courier

## Purpose
Provides a reusable operation to pack essential items for birthday orders with courier delivery and gift wrap.

## When to Use
When courier delivery is true, birthday is true, and gift_wrap is true.

## Inputs / Expected Context
- Current order attributes including courier, birthday, and gift_wrap status.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]
2. Pack `c` if `birthday` is true.
3. Pack `e` if `gift_wrap` is true.
4. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Verification
Check that the box contains exactly one unit of a, b, f, and any additional items (c, e) based on their conditions, with no extras.

## Constraints / Guardrails
- Only applicable when courier is true.
- Does not handle other conditions like member or first_order unless explicitly required.
- Sealing is restricted to when the box contains exactly one unit of each required item.

## Output
A sealed box containing one unit each of a, b, f, and any additional items (c, e) based on the order's conditions.
