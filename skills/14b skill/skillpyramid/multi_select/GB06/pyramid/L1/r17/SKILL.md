---
name: multi-select-gb06-r17
description: |
  Gift-Packing Skill for Profile-15 with conditional inclusion logic
---

# Gift-Packing Skill for Profile-15

## Purpose
Pack gift boxes for Profile-15 customers using attribute-based item inclusion rules.

## When to Use
When processing orders for Profile-15 customers that require conditional item inclusion based on order attributes.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: item inclusion rules based on order attributes]
2. Pack all items identified by the conditional-item-inclusion skill.
3. Seal the box only when all required items are included (no extras).

## Verification
- Confirm that items are included only when their corresponding attribute is true.
- Ensure no items are included without explicit attribute-based rules from the conditional-item-inclusion skill.

## Constraints / Guardrails
- This skill relies entirely on the conditional-item-inclusion skill for item inclusion logic.
- Items like `d`, `x`, and `y` may require additional validation for inclusion.
- This is a higher-level skill that delegates to the conditional-item-inclusion atomic rule.

## Output
A sealed gift box containing exactly the items required by the conditional-item-inclusion skill for the current order.
