---
name: multi-select-gb08-r19
description: |
  Packs items for courier delivery with conditional logic for birthday and member status.
---

# Gift Packing for Profile-02

## Purpose
Packs essential items for courier delivery, including conditional additions for birthday and member status.

## When to Use
When courier delivery is true and the task requires packing items a, b, f, and potential additions for birthday or member status.

## Inputs / Expected Context
- Current order attributes, including courier, birthday, and member status.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: a, b, f]
2. Pack item `c` if `birthday` is true.
3. Seal the box only after confirming the box contains exactly one unit of each required item and no others.

## Verification
Check that the box contains exactly one unit of a, b, f, and c (if applicable) with no extras.

## Constraints / Guardrails
- Only applicable when courier is true.
- Does not handle other conditions like gift_wrap or first_order.
- Ensures no duplicate items are added beyond the specified requirements.

## Output
A sealed box containing one unit each of a, b, f, and c (if birthday is true).
