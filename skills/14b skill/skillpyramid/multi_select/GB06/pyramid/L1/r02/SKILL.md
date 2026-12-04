---
name: multi-select-gb06-r02
description: |
  Provisional Skill for Gift Box Packing with Conditional Logic
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack a gift box based on observed order attributes using a reusable conditional logic system.

## When to Use
When processing an order with known attributes (`gift_wrap`, `first_order`, etc.) and no conflicting evidence about item inclusion rules.

## Inputs / Expected Context
- Order attributes (`gift_wrap`, `first_order`, `birthday`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules]
2. Pack all items returned by the conditional-item-inclusion skill.
3. Seal the box after adding the determined items.

## Verification
- Confirm the conditional-item-inclusion skill correctly evaluated the order attributes.
- Ensure the box contains exactly the items specified by the reused logic.

## Constraints / Guardrails
- This skill relies on the accuracy of the conditional-item-inclusion rules.
- Untested attribute combinations (e.g., `member` or `courier` effects) may require additional validation.

## Output
A sealed gift box containing items determined by the conditional-item-inclusion skill based on the current order's attributes.
