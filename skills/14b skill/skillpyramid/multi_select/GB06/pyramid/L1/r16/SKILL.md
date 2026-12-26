---
name: multi-select-gb06-r16
description: |
  Gift Box Packing Skill (Provisional) with conditional first-order item inclusion
---

# Gift Box Packing Skill (Provisional)

## Purpose
Pack gift boxes according to observed conditions while delegating first-order item inclusion to a lower-level atomic skill.

## When to Use
When processing gift box packing tasks with uncertain attribute dependencies, particularly when first_order: true is detected.

## Inputs / Expected Context
- Order slip with attributes (birthday, first_order, gift_wrap, courier)
- Shelf items a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)
- Access to pack() and seal() tools

## Workflow
1. [reuse skill: conditional-first-order-items | when: first_order: true | provides: inclusion of a, b, d]
2. Pack item c (Birthday card) if birthday: true
3. If courier: true, tentatively include f (Extra cushioning pad)
4. Pack item e (Decorative ribbon) if gift_wrap: true (untested hypothesis)
5. Seal only when the box contains exactly one unit of every required item

## Verification
- Confirm first_order: true triggers inclusion of a, b, d via reuse reference
- Verify item c is present when birthday: true
- Confirm f is included when courier: true (if supported by testing)
- Ensure no extra items are packed beyond required conditions

## Constraints / Guardrails
- Delegates first_order: true handling to conditional-first-order-items
- Maintains uncertainty around f, e, and b requirements
- Does not handle exclusion rules for other items
- Requires explicit first_order: true detection for item inclusion

## Output
A gift box containing:
- a (Tea), b (Cookies), d (Tasting sample) when first_order: true
- c (Birthday card) when birthday: true
- f (Extra cushioning pad) when courier: true (if valid)
- Exactly one unit of each required item
