---
name: multi-select-gb06-r20
description: |
  Gift Packing Skill for Profile-09 with conditional inclusion logic
---

# Gift Packing Skill for Profile-09

## Purpose
Pack a gift box for Profile-09 using conditional item inclusion based on order attributes.

## When to Use
When processing an order for Profile-09 that requires gift packing with conditional item inclusion.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: item inclusion rules based on order attributes]
2. Seal the box after all required items are packed according to the conditional inclusion rules.

## Verification
- Confirm that items are included only when their corresponding attribute is true as determined by the conditional-item-inclusion skill.
- Ensure no items are included without explicit attribute-based rules from the conditional-item-inclusion skill.

## Constraints / Guardrails
- This skill relies on the conditional-item-inclusion skill for item inclusion logic.
- Items like `d`, `x`, and `y` require additional validation for inclusion as per the conditional-item-inclusion skill.
- This is a higher-level skill that delegates to the conditional-item-inclusion atomic skill.

## Output
A sealed gift box containing items determined by the conditional-item-inclusion skill based on the current order's attributes.
