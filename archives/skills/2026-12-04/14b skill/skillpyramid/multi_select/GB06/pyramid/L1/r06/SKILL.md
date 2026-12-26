---
name: multi-select-gb06-r06
description: |
  Provisional Gift-Packing Skill (Based on R06) with conditional inclusion logic
---

# Provisional Gift-Packing Skill (Based on R06)

## Purpose
Pack items for a gift order using attribute-driven inclusion rules, delegating to a shared conditional logic skill.

## When to Use
When processing an order with known attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`) and needing to pack items accordingly.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: list of required items based on order attributes]
2. Pack all items returned by the conditional-item-inclusion skill.
3. Seal the box when all required items are packed.

## Verification
- Confirm that items are included only when their corresponding attribute is true (as defined by `conditional-item-inclusion`).
- Ensure no items are included without explicit attribute-based rules from the shared skill.

## Constraints / Guardrails
- This skill relies on the `conditional-item-inclusion` skill for item selection rules.
- Items like `d`, `x`, and `y` may require additional validation for inclusion.
- This is a provisional skill; higher-level skills may override or extend these conditions.

## Output
A sealed gift box containing items determined by the `conditional-item-inclusion` skill based on the current order's attributes.
