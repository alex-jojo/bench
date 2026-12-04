---
name: multi-select-gb06-r01
description: |
  Gift Box Packing with Conditional Item Inclusion
---

# Gift Box Packing with Conditional Item Inclusion

## Purpose
Pack items in a gift box based on order attributes using a reusable conditional inclusion rule.

## When to Use
When executing gift box packing for an order with known attributes (`birthday`, `gift_wrap`, `first_order`, `courier`).

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`)
- Shelf item definitions (item ID to name mapping)
- Reuse of `conditional-item-inclusion` skill

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: item inclusion rules based on order attributes]
2. Pack all items identified by the `conditional-item-inclusion` skill.
3. Verify that no items are packed without explicit attribute-based rules.

## Verification
- Confirm that items are included only when their corresponding attribute is true (e.g., `c` when `birthday`: true, `e` when `gift_wrap`: true, `a`/`b` when `first_order`: true, `f` when `courier`: true).
- Ensure no items are included without explicit rules from `conditional-item-inclusion`.

## Constraints / Guardrails
- This skill relies entirely on the `conditional-item-inclusion` rules for item selection.
- Items like `d` (Tasting Sample), `x` (Brand Sticker), and `y` (Coaster) require further validation for inclusion.
- This skill does not handle complex attribute combinations or exclusion rules beyond those defined in the reused skill.

## Output
A gift box containing exactly the items determined by the `conditional-item-inclusion` skill based on the current order attributes.
