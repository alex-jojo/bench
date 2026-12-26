---
name: multi-select-gb12-r20
description: |
  Gift-Packing Skill for Profile-30 with atomic inclusion delegation
---

# Gift-Packing Skill for Profile-30

## Purpose
Delegate attribute-based item inclusion and sealing validation to a lower-level atomic skill while maintaining profile-specific constraints.

## When to Use
When packing gift boxes for Profile-30 customers with known attribute dependencies (gift_wrap, courier, first_order).

## Inputs / Expected Context
- Order attributes (`gift_wrap`, `courier`, `first_order`)
- Shelf items with known inclusion rules
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute checks needed | provides: item inclusion and sealing validation]
2. Confirm that the shared skill's inclusion rules align with Profile-30 requirements:
   - `d` (Tasting sample) is included when `gift_wrap` is true
   - `f` (Extra cushioning pad) is included when `courier` is true
   - `b` (Cookies) is included when `first_order` is true
3. Validate that the shared skill's sealing procedure is followed strictly (exactly one unit of required items with no extras)

## Verification
- Confirm the shared skill's inclusion of `d`, `f`, and `b` based on attributes
- Ensure no unneeded items are present in the box
- Validate that sealing occurs only after all required items are included

## Constraints / Guardrails
- Item `e` (Decorative ribbon) is included per shared skill rules when `gift_wrap` is true, but original testing showed task failure despite inclusion of `d` and `f` (possible missing required item)
- Maintain strict sealing requirements as enforced by the shared skill

## Output
A sealed box containing exactly one unit of every required item (d, f, b) based on order attributes and no unneeded items.
