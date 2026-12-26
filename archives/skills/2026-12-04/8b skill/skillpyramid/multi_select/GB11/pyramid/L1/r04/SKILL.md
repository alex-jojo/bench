---
name: multi-select-gb11-r04
description: |
  Gift Packing Skill (Provisional) with conditional item inclusion
---

# Gift Packing Skill (Provisional) with Conditional Item Inclusion

## Purpose
Apply conditional item inclusion rules for gift packing based on order attributes, leveraging shared logic for consistency.

## When to Use
- When packing a gift box with conditional item requirements
- When order attributes like `first_order` or `birthday` are known

## Inputs / Expected Context
- Order attributes: `first_order`, `birthday`
- Shelf item IDs: b (Cookies), d (Tasting sample), c (Birthday card)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: first_order is true | provides: b, d]
2. [reuse skill: conditional-item-inclusion | when: birthday is true | provides: c]
3. Seal only after confirming the box contains exactly the required items (b, d for first_order; c for birthday)

## Verification
- Confirm items are included exactly when their corresponding attribute is true
- Ensure no unneeded items are packed

## Constraints / Guardrails
- Does not handle untested or conflicting rules (e.g., `a` for `gift_wrap`)
- Assumes no overlap between attribute conditions unless explicitly stated

## Output
- A box containing only items required by the active order attributes
