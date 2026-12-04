---
name: multi-select-gb06-r13
description: |
  Gift Packing Skill for Profile-14 with conditional inclusion logic
---

# Gift Packing Skill for Profile-14

## Purpose
Pack gift boxes for Profile-14 customers using attribute-based item inclusion rules.

## When to Use
When processing orders for Profile-14 customers, especially when gift wrapping or courier delivery is requested.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)
- Current observation of the packing box state

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion list]
2. Pack all items returned by the conditional-item-inclusion skill.
3. Seal the box when all required items are packed (no over/under-packing).

## Verification
- Confirm that items are included only when their corresponding attribute is true.
- Ensure no items are included without explicit attribute-based rules from conditional-item-inclusion.

## Constraints / Guardrails
- This skill relies entirely on the conditional-item-inclusion rules for item selection.
- Items like `d`, `x`, and `y` require validation through conditional-item-inclusion before inclusion.
- This is a foundational rule; higher-level skills may override or extend these conditions.

## Output
A sealed gift box containing items determined by the conditional-item-inclusion skill based on the current order's attributes.
