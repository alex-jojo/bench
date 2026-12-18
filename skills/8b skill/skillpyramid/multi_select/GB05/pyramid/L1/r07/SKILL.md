---
name: multi-select-gb05-r07
description: |
  Skill for packing birthday-themed gift boxes with conditional item rules
---

# Birthday Order Gift Box Packing with Conditional Item Rules

## Purpose
Packs a birthday-themed gift box by conditionally including items based on order attributes, delegating conditional logic to a shared skill.

## When to Use
- When packing a gift box for a birthday order
- When evaluating item inclusion based on order attributes like `birthday`

## Inputs / Expected Context
- Order attributes: `birthday` (bool)
- Shelf item IDs: `c` (Birthday card), `e` (Decorative ribbon)

## Workflow
1. [reuse skill: conditional-item-packing-based-on-order-attributes | when: `birthday` is true | provides: attribute-driven item inclusion]
2. Pack `c` (Birthday card) and `e` (Decorative ribbon) explicitly for birthday orders
3. Seal the box after confirming all required items (based on observed rules)

## Verification
- Confirm `c` and `e` are included when `birthday` is true
- Ensure no extras or omissions in the final box

## Constraints / Guardrails
- Only includes `c` and `e` for birthday orders
- Delegates conditional logic to the shared skill
- No other items are included unless explicitly defined

## Output
- A box containing exactly one unit of `c` and `e` when `birthday` is true
- No unneeded items included
- Ready for sealing when all requirements are met
