---
name: multi-select-gb06-r15
description: |
  Gift-Packing Skill for Profile-02 using conditional rules
---

# Gift-Packing Skill for Profile-02

## Purpose
Pack items based on order attributes using a reusable conditional inclusion logic.

## When to Use
When processing an order with known attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`).

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)

## Workflow
[reuse skill: conditional-item-inclusion | when: evaluating item inclusion rules | provides: list of item IDs to pack]
1. Evaluate required items using the `conditional-item-inclusion` skill.
2. Pack each required item using `pack(item)` calls.
3. Seal the box once all required items are included.

## Verification
- Confirm that items are included only when their corresponding attribute is true (as defined by `conditional-item-inclusion`).
- Ensure no items are included without explicit attribute-based rules from `conditional-item-inclusion`.

## Constraints / Guardrails
- This skill relies on `conditional-item-inclusion` for item inclusion logic.
- Items like `d`, `x`, and `y` may require additional validation beyond `conditional-item-inclusion`.
- Task failure may occur if `conditional-item-inclusion` returns conflicting or incomplete rules.

## Output
A sealed gift box containing exactly one unit of every item required by `conditional-item-inclusion` based on the current order attributes.
