---
name: multi-select-gb03-r13
description: |
  Provisional Skill for Gift Box Packing using conditional item inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box by delegating item selection to the `conditional-item-inclusion` skill, ensuring only attribute-driven items are included.

## When to Use
Use this skill during gift box packing when order attributes (`birthday`, `gift_wrap`, `courier`) may require specific items.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`.
- Shelf items available for inclusion.
- Access to the `conditional-item-inclusion` skill for item selection.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes are known | provides: list of items to include based on `birthday`, `gift_wrap`, and `courier`]
2. Pack exactly the items returned by the `conditional-item-inclusion` skill.
3. Seal the box only when it contains the precise items from step 1 (no additions or omissions).

## Verification
- Confirm item `c` (Birthday card) is included if `birthday` is true.
- Confirm item `e` (Decorative ribbon) is included if `gift_wrap` is true.
- Confirm item `f` (Extra cushioning pad) is included if `courier` is true.
- Ensure no other items (e.g., `d`, `a`, `x`, `b`) are present unless explicitly required by the shared skill.

## Constraints / Guardrails
- This skill does not implement conditional logic directly; it strictly delegates to `conditional-item-inclusion`.
- Items outside the shared skill's output are explicitly excluded.
- Assumes `conditional-item-inclusion` correctly handles attribute-based item selection.

## Output
A gift box containing only items returned by the `conditional-item-inclusion` skill, sealed when the correct items are present.
