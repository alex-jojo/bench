---
name: multi-select-gb06-r09
description: |
  Gift-Packing Skill for Profile-30 with conditional logic reuse
---

# Gift-Packing Skill for Profile-30

## Purpose
Pack a gift box for Profile-30 customers using attribute-driven item inclusion rules.

## When to Use
When processing orders for Profile-30 customers with known order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`).

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion rules | provides: list of required items]
2. Pack all items identified by the conditional-item-inclusion skill in any order.
3. Seal the box when all required items are included and no extra items are added.

## Verification
- Confirm that items are included only when their corresponding attribute is true (as determined by conditional-item-inclusion).
- Ensure no items are included without explicit attribute-based rules.
- Validate that the sealed box contains exactly the items returned by conditional-item-inclusion.

## Constraints / Guardrails
- This skill relies on conditional-item-inclusion for item selection; if that skill changes, this workflow may need adjustment.
- Items like `d`, `x`, and `y` require additional validation for inclusion in some contexts.
- This is a specialized implementation for Profile-30; broader use may require additional constraints.

## Output
A sealed gift box containing exactly the items determined by conditional-item-inclusion based on the current order's attributes.
