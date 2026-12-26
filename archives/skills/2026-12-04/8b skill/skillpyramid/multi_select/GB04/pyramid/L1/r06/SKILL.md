---
name: multi-select-gb04-r06
description: |
  Gift Packing Skill with Conditional Item Inclusion
---

# Gift Packing Skill with Conditional Item Inclusion

## Purpose
Determines required items for a gift box based on order attributes using conditional logic.

## When to Use
- When packing gifts with conditional item requirements
- When evaluating item inclusion based on order attributes

## Inputs / Expected Context
- Order attributes: birthday (bool), member (bool), first_order (bool), courier (bool), gift_wrap (bool)
- Shelf item IDs (a, b, c, d, e, f, y)

## Workflow
1. [reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional inclusion logic]
2. Collect all items that meet inclusion criteria from the conditional evaluation
3. Verify final box contains exactly required items and no unneeded ones

## Verification
- Confirm items are included exactly when their conditions are met
- Ensure no items are included when conditions are false

## Constraints / Guardrails
- Only applies to items a, b, c, d, e, f, y
- Conditions are mutually exclusive per item
- Does not handle packing or sealing operations

## Output
Box containing exactly the required items based on order attributes
