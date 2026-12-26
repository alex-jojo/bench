---
name: multi-select-gb12-r12
description: |
  Skill: Gift Box Packing Rules with Conditional Item Inclusion
---

# Skill: Gift Box Packing Rules with Conditional Item Inclusion  
## Purpose
Executes gift box packing by reusing conditional item inclusion logic based on order attributes.

## When to Use
- When packing a gift box with `gift_wrap`, `member`, `first_order`, or `birthday` attributes set to true.

## Inputs / Expected Context
- `member` (boolean): Indicates if the customer is a store member.
- `first_order` (boolean): Indicates if this is the customer's first purchase.
- `birthday` (boolean): Indicates if the order is for a birthday occasion.
- `gift_wrap` (boolean): Indicates if gift wrapping is requested.

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-order-attributes | when: gift_wrap, member, first_order, or birthday attributes are present | provides: required items list]
2. Pack each item in the list returned by the shared skill.
3. Seal the box only when it contains exactly the required items (as per the policy).

## Verification
- Confirm the box contains exactly the items specified by the shared skill's active attributes.
- Ensure no extras or omissions.

## Constraints / Guardrails
- Relies on the shared skill for item inclusion logic.
- Does not handle items like `f (Extra cushioning pad)` or `x (Brand sticker)` unless explicitly required by other logic.

## Output
- A sealed box containing items determined by the shared skill's rules.
