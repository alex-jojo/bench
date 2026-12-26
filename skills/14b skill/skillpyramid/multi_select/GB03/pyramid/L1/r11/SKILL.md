---
name: multi-select-gb03-r11
description: |
  Gift-Packing Skill for Profile-29 with conditional item inclusion
---

# Gift-Packing Skill for Profile-29

## Purpose
Pack a gift box for Profile-29 using conditional item inclusion based on order attributes and specific item rules.

## When to Use
This skill is used during the packing process for Profile-29 when evaluating which items to include in the gift box based on the current order's attributes.

## Inputs / Expected Context
- Current order attributes: `birthday`, `gift_wrap`, `courier`, `first_order`.
- Shelf items available for inclusion.
- Reuse reference to [reuse skill: conditional-item-inclusion | when: order attributes | provides: conditional item inclusion].

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes | provides: conditional item inclusion]
2. Check if `gift_wrap` is true. If so, include items `a` (Tea) and `b` (Cookies).
3. Seal the box only when all required items are present (no extras).

## Verification
- Confirm that item `c` (Birthday card) is included when `birthday` is true via the reused skill.
- Confirm that item `f` (Extra cushioning pad) is included when `courier` is true via the reused skill.
- Confirm that items `a` (Tea) and `b` (Cookies) are included when `gift_wrap` is true.
- Ensure that no other items are included unless explicitly required by the above steps.

## Constraints / Guardrails
- This skill delegates birthday and courier-based item inclusion to `conditional-item-inclusion`.
- Retains explicit handling for gift_wrap-based items (`a` and `b`).
- Items not specified by these conditions are not included unless handled by other skills.

## Output
A list of items to include in the gift box based on the current order's attributes, with conditional inclusion of `c` and `f` via delegation and `a`/`b` via direct checks.
