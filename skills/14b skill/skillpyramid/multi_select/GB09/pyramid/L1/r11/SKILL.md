---
name: multi-select-gb09-r11
description: |
  Provisional Skill for Gift Box Packing with Reuse Reference
---

# Provisional Skill for Gift Box Packing with Reuse Reference

## Purpose
Pack gift box contents according to order attributes while delegating courier-specific cushioning logic to a shared atomic skill.

## When to Use
When processing gift box packing for an order with the following attributes:
- birthday: false
- gift_wrap: true
- first_order: true
- courier: true (triggers shared cushioning logic)

## Inputs / Expected Context
- Order attributes (birthday, gift_wrap, first_order, courier)
- Shelf inventory with items a-y
- Current packing state (box contents)

## Workflow
1. **Exclude non-required items**: Do not include items not explicitly required by order attributes (e.g., birthday card for non-birthday orders).
2. **Handle gift wrapping**: Include decorative ribbon (e) if gift_wrap: true, but verify against reward feedback.
3. **Delegate courier cushioning**: [reuse skill: pack-extra-cushioning-pad-for-courier | when: courier delivery | provides: conditional inclusion of item f]
4. **Avoid unconfirmed additions**: Do not include tasting samples (d), coasters (y), or extra items unless explicitly validated by reward feedback.
5. **Seal only when correct**: Confirm box contains exactly required items before sealing.

## Verification
- Validate item f inclusion matches courier delivery status
- Ensure no unconfirmed items (d, y, etc.) are present
- Confirm task_success is true after sealing

## Constraints / Guardrails
- Only applies to orders with gift_wrap: true and first_order: true
- Does not handle birthday-specific items (c) for non-birthday orders
- Requires explicit validation for items beyond the shared cushioning logic

## Output
- Correctly packed gift box with:
  - Required items based on order attributes
  - Item f included only when courier: true
  - No unconfirmed or extraneous items
