---
name: multi-select-gb06-r03
description: |
  Gift-Packing Skill (Profile-23) with conditional inclusion logic
---

# Gift-Packing Skill (Profile-23) with Conditional Inclusion

## Purpose
Pack a gift box using attribute-based item inclusion rules for core items, with fallback to atomic conditional logic for standardized decisions.

## When to Use
When processing orders with known `birthday`, `gift_wrap`, `first_order`, and `courier` attributes, particularly when resolving conflicts between required and excluded items.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)
- [reuse skill: conditional-item-inclusion | when: attribute evaluation | provides: item inclusion rules]

## Workflow
1. **Evaluate Conditional Rules**: Use the `conditional-item-inclusion` skill to determine required items based on current order attributes.
2. **Pack Required Items**: Execute `pack(item)` for each item returned by the conditional logic.
3. **Verify Compliance**: Ensure only items with explicit attribute-based rules are included (e.g., `c` when `birthday: true`, `e` when `gift_wrap: true`).
4. **Seal Box**: Call `seal()` when all required items are packed and no unapproved items are present.

## Verification
- Confirm `c` is included if `birthday: true` (per conditional logic).
- Ensure `e` is excluded if `gift_wrap: false` (per conditional logic).
- Validate that only items with defined rules (e.g., `a`, `b`, `f`) are packed based on their attributes.

## Constraints / Guardrails
- Items like `d`, `x`, and `y` may still require additional validation beyond basic attribute checks.
- This skill relies on the `conditional-item-inclusion` skill's output for decision-making.
- Excludes items not covered by the atomic conditional rules unless explicitly confirmed.

## Output
A gift box containing only items explicitly required by the `conditional-item-inclusion` logic for the current order attributes.
