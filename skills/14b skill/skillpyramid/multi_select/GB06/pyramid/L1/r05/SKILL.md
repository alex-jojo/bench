---
name: multi-select-gb06-r05
description: |
  Gift-Packing Skill (Profile-06) with conditional logic reuse
---

# Gift-Packing Skill (Profile-06)

## Purpose
Pack items based on order attributes using a shared conditional inclusion logic

## When to Use
When processing orders with known `first_order` status and other attributes

## Inputs / Expected Context
- Order attributes (`first_order`, `birthday`, `gift_wrap`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
1. [reuse skill: conditional-item-inclusion | when: evaluating item inclusion | provides: attribute-based item rules]
2. Pack one unit each of items identified by the conditional-item-inclusion skill
3. Seal the box immediately after packing
4. Do not include any items not explicitly required by the conditional-item-inclusion logic

## Verification
- Confirm that items are included only when their corresponding attribute is true via the conditional-item-inclusion skill
- Ensure no items are included without explicit attribute-based rules from the shared logic

## Constraints / Guardrails
- This skill relies entirely on the conditional-item-inclusion rules for item selection
- Items like `d`, `x`, and `y` may require additional validation through the shared logic
- This is a profile-specific application of the foundational conditional rules

## Output
A sealed box containing items determined by the conditional-item-inclusion logic based on the current order attributes
