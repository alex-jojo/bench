---
name: multi-select-gb07-r01
description: |
  Skill: Gift Box Packing for Profile-18 with Conditional Item Inclusion
---

# Skill: Gift Box Packing for Profile-18  
## Purpose
Packs items based on conditional attributes for Profile-18 using reusable conditional logic.

## When to Use
- When packing a gift box for Profile-18 with conditional item inclusion rules.

## Inputs / Expected Context
- `member`: Boolean indicating if the customer is a store member.
- `courier`: Boolean indicating if delivery is via courier.
- `gift_wrap`: Boolean indicating if gift wrapping is requested.
- `birthday`: Boolean indicating if the occasion is a birthday.
- `first_order`: Boolean indicating if this is the customer's first order.

## Workflow
1. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack a]
2. [reuse skill: conditional-item-inclusion | when: member is true | provides: pack b]
3. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack d]
4. [reuse skill: conditional-item-inclusion | when: courier is true | provides: pack f]
5. Seal the box after confirming all required items are included.

## Verification
- Confirm the box contains `a`, `b`, `d`, and `f` when their respective conditions are true.

## Constraints / Guardrails
- Only valid shelf items can be packed.
- Attributes must be one of the defined order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`).

## Output
- The box contains exactly the items required by the conditional attributes for Profile-18.
