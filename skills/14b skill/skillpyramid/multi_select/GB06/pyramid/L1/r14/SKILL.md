---
name: multi-select-gb06-r14
description: |
  Gift Packing Skill with conditional item inclusion
---

# Gift Packing Skill with Conditional Logic

## Purpose
Pack items for a gift box based on order attributes using a reusable conditional inclusion rule.

## When to Use
When processing an order with `first_order: true` and other attributes that may trigger item inclusion.

## Inputs / Expected Context
- Order attributes (`first_order`, `birthday`, `gift_wrap`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating order attributes | provides: item inclusion rules]
2. Pack all items identified by the conditional-item-inclusion skill.
3. Seal the box after adding the required items.

## Verification
- Confirm that items are included only when their corresponding attribute is true (e.g., `a`, `b`, `d` when `first_order: true`).
- Ensure no items are included without explicit attribute-based rules from the conditional-item-inclusion skill.

## Constraints / Guardrails
- Relies on the conditional-item-inclusion skill's rules for item inclusion.
- Items like `d` (Tasting sample) and `x` (Brand sticker) may require additional validation.
- This rule applies only to the observed profile (`first_order: true`, `member: true`, `courier: true`). 

## Output
A sealed gift box containing items determined by the conditional-item-inclusion skill based on the current order attributes.
