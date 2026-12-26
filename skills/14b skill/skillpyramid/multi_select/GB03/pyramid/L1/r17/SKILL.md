---
name: multi-select-gb03-r17
description: |
  Skill: Gift Box Packing Policy (Revised)
---

# Gift Box Packing Policy (Revised)

## Purpose
Determine required items for the gift box using conditional logic and ensure correct inclusion based on order attributes.

## When to Use
Used during the packing process when evaluating which items to include in the gift box based on the current order's attributes and the shared conditional logic.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`, `member`.
- Shelf items available for inclusion.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes | provides: conditional item inclusion]
2. Check if `member` is true. If so, include item `x` (Brand sticker).
3. Avoid packing unneeded items (e.g., `x` when `member` is false).
4. Seal the box only when all required items are present and no extras.

## Verification
- Confirm that items `c`, `e`, and `f` are included based on `birthday`, `gift_wrap`, and `courier` via the shared skill.
- Confirm that item `x` is included only when `member` is true.
- Ensure no extra items are packed beyond the required ones.

## Constraints / Guardrails
- This skill relies on the `conditional-item-inclusion` skill for handling `birthday`, `gift_wrap`, and `courier` attributes.
- Item `x` is only included if `member` is true; otherwise, it is excluded.
- Do not assume item order matters; focus on presence/absence based on attributes.

## Output
A list of items to include in the gift box based on the current order's attributes, including delegation to the shared conditional logic and specific handling for `x` based on `member`.
