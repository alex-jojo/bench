---
name: multi-select-gb02-r07
description: |
  Gift Box Packing Policy using conditional-item-inclusion for item selection
---

# Gift Box Packing Policy with Conditional Item Inclusion  
## Purpose
Apply conditional-item-inclusion logic to determine gift box contents based on order attributes.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like gift_wrap, birthday, first_order, or member are known

## Inputs / Expected Context
- `gift_wrap` (boolean): Gift wrapping request status
- `birthday` (boolean): Birthday occasion indicator
- `first_order` (boolean): First-time customer status
- `member` (boolean): Store membership status
- `courier` (boolean): Delivery method

## Workflow
1. [reuse skill: conditional-item-inclusion | when: gift_wrap, birthday, first_order, or member is true | provides: conditional item inclusion logic]
2. Seal the box only after confirming all required items are included and no extras.

## Verification
- Confirm the box contains exactly the items specified by the active attributes
- Ensure no unneeded items are included (e.g., `x`, `y`, `f` unless explicitly required)

## Constraints / Guardrails
- Relies on conditional-item-inclusion for item selection logic
- Excludes items with unresolved conditions (e.g., `d`, `f`, `x`, `y`)
- Does not handle items dependent on untested attributes (e.g., `courier` for `f`)

## Output
- A sealed box containing exactly the items required by the active order attributes
