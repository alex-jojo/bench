---
name: multi-select-gb08-r13
description: |
  Gift Packing Skill for Profile-25 with reusable courier item packing
---

# Gift Packing Skill for Profile-25

## Purpose
Provides a reusable operation to pack essential items for courier delivery and handle additional packaging requirements.

## When to Use
When courier delivery is true and the task requires packing items a (Tea), b (Cookies), and f (Extra cushioning pad). Also applicable when gift_wrap is true for additional items.

## Inputs / Expected Context
- Current order attributes, including courier status, birthday, and gift_wrap.

## Workflow
1. [reuse skill: pack-courier-items | when: courier is true | provides: pack a, b, f]
2. Pack x (Brand sticker) if gift_wrap is true.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Verification
Check that the box contains exactly one unit of a, b, f, and x (if applicable) with no extras.

## Constraints / Guardrails
- Only applicable when courier is true.
- Does not handle other conditions like birthday or first_order beyond their specified rules.
- Must ensure no extra items are packed beyond the defined requirements.

## Output
A sealed box containing one unit each of a, b, f, and x (if gift_wrap is true) with no additional items.
