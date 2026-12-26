---
name: multi-select-gb01-r04
description: |
  Gift-Packing Skill for Profile-11 (Trajectory R04) with conditional item inclusion
---

# Gift-Packing Skill for Profile-11 (Trajectory R04)

## Purpose
Pack gift boxes for Profile-11 (Trajectory R04) while delegating conditional item inclusion to a reusable atomic skill.

## When to Use
Used when processing gift box packing for Profile-11 (Trajectory R04) where order attributes (`birthday`, `gift_wrap`, `courier`) may require specific items.

## Inputs / Expected Context
- Order attributes: `birthday`, `gift_wrap`, `courier` (boolean values)
- Shelf inventory visibility for all items
- Access to the `conditional-item-inclusion` skill

## Workflow
1. [reuse skill: conditional-item-inclusion | when: order attributes present | provides: conditional item inclusion]
2. Avoid packing **a (Tea)** or **b (Cookies)** as they are unneeded in this profile.
3. Seal only after confirming all required items are included (unresolved items may require further testing).

## Verification
- Confirm **a (Tea)** and **b (Cookies)** are excluded.
- Ensure the `conditional-item-inclusion` skill has correctly handled `c`, `e`, and `f` based on order attributes.
- Validate no extraneous items are present in the box.

## Constraints / Guardrails
- Explicitly excludes **a (Tea)** and **b (Cookies)** regardless of order attributes.
- Relies on `conditional-item-inclusion` for handling `c`, `e`, and `f` based on `birthday`, `gift_wrap`, and `courier`.
- Does not override other packing rules for items not governed by these attributes.

## Output
A gift box containing:
- Excluded items: `a`, `b`
- Conditionally included items: `c`, `e`, `f` (as determined by `conditional-item-inclusion`)
- No extraneous items
