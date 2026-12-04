---
name: multi-select-gb06-r12
description: |
  Gift Box Packing with Conditional Item Inclusion (Instance R12)
---

# Gift Box Packing with Conditional Item Inclusion (Instance R12)

## Purpose
Pack a gift box using attribute-based item inclusion rules derived from order attributes, ensuring compliance with verified conditional logic.

## When to Use
When processing an order with known attributes (`birthday`, `gift_wrap`, `first_order`, `courier`) and needing to pack items according to validated rules.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: list of required items]
2. Pack each item identified by the conditional-item-inclusion skill.
3. Seal the box after all required items are packed.

## Verification
- Confirm that items are included only when their corresponding attribute is true (e.g., `e` if `gift_wrap` is true, `f` if `courier` is true).
- Ensure the sealed box contains exactly the items determined by the conditional-item-inclusion skill.

## Constraints / Guardrails
- This skill relies entirely on the conditional-item-inclusion rules for item selection.
- If `gift_wrap` is true, decorative ribbon (`e`) must be included (previously omitted in this instance).
- The failure in the original attempt likely stemmed from missing items like `e` when `gift_wrap` was true.

## Output
A sealed gift box containing items determined by the conditional-item-inclusion skill based on the current order's attributes.
