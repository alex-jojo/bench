---
name: multi-select-gb05-r16
description: |
  Gift Box Packing Skill with conditional item inclusion
---

# Gift Box Packing Skill

## Purpose
Pack a gift box according to order attributes, delegating standard item inclusion to a reusable conditional logic.

## When to Use
When processing gift box packing tasks with known order attributes (birthday, gift_wrap, courier).

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier`
- Shelf items: a (Tea), b (Cookies), c (Birthday card), d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), y (Coaster)

## Workflow
1. [reuse skill: conditional-gift-item-inclusion | when: evaluating order attributes | provides: inclusion of c, e, f based on birthday/gift_wrap/courier]
2. Exclude all non-standard items (a, b, d, x, y) unless explicitly required by other packing rules
3. Call `seal()` only when the box contains exactly the required items (no extras, no omissions)

## Verification
- Confirm that the box contains items from the conditional-gift-item-inclusion skill only
- Ensure no unrequired items (a, b, d, x, y) are present
- Validate that seal() is called only when all required items are included

## Constraints / Guardrails
- This skill relies on conditional-gift-item-inclusion for c, e, f logic
- Explicitly excludes items a, b, d, x, y unless handled by other skills
- Must be combined with other skills for complete packing logic

## Output
A sealed gift box containing only the standard items (c, e, f) required by order attributes, with no extraneous items
