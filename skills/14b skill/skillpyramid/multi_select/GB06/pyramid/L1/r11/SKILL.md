---
name: multi-select-gb06-r11
description: |
  Provisional Gift-Packing Skill with Conditional Logic
---

# Provisional Gift-Packing Skill with Conditional Logic

## Purpose
Pack gift boxes using attribute-based item inclusion rules derived from order attributes.

## When to Use
When processing gift orders with known attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`).

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `first_order`, `courier`, `member`)
- Shelf item definitions (item ID to name mapping)
- [reuse skill: conditional-item-inclusion | when: attribute evaluation | provides: item inclusion list]

## Workflow
1. Evaluate order attributes using [reuse skill: conditional-item-inclusion] to determine required items.
2. Pack exactly one unit of each item returned by the conditional-item-inclusion skill.
3. Seal the box only when the required items match the evaluated list and no extraneous items are present.

## Verification
- Confirm the box contains only items explicitly included by the conditional-item-inclusion skill.
- Ensure no items are packed without explicit attribute-based inclusion rules.

## Constraints / Guardrails
- This skill strictly delegates to conditional-item-inclusion; no local overrides are allowed.
- Items like `d` (Tasting sample) and `x` (Brand sticker) are included only if explicitly validated by the atomic rule.
- Task failure occurs if the box contains items not returned by the conditional-item-inclusion skill.

## Output
A sealed gift box containing exactly the items determined by the conditional-item-inclusion skill based on current order attributes.
