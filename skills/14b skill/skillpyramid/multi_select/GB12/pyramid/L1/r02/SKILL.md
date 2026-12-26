---
name: multi-select-gb12-r02
description: |
  Skill: Gift Box Packing Policy (Profile-14) with atomic inclusion checks
---

# Gift Box Packing Policy (Profile-14)

## Purpose
Pack a gift box with specific items (d, a, b, e) based on order attributes using attribute-driven inclusion logic.

## When to Use
When handling orders where:
- `d` (Tasting sample) is required for `first_order=true`
- `a` (Tea) and `b` (Cookies) are required for `first_order=true` and `member=true`
- `e` (Decorative ribbon) is required for `gift_wrap=true`

## Inputs / Expected Context
- Order attributes (`first_order`, `member`, `gift_wrap`)
- Shelf items with known inclusion rules
- Current box contents

## Workflow
[reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute-driven inclusion | provides: strict item validation and sealing]

1. Evaluate order attributes to determine inclusion of:
   - `d` (Tasting sample) if `first_order` is true
   - `a` (Tea) and `b` (Cookies) if `first_order` and `member` are both true
   - `e` (Decorative ribbon) if `gift_wrap` is true
2. Delegate packing and sealing validation to the atomic skill, which ensures:
   - Only required items are included
   - Exactly one unit of each required item is packed
   - No unneeded items (f, x, y) are included
   - Sealing occurs only when requirements are fully met

## Verification
- Confirm the atomic skill's verification steps are followed
- Ensure `d`, `a`, `b`, and `e` are included according to attribute rules
- Validate no unneeded items are present in the box

## Constraints / Guardrails
- Only items explicitly covered by attribute rules (d, a, b, e) may be included
- Packing unneeded items (f, x, y) invalidates the box
- Sealing must occur only after atomic validation confirms compliance

## Output
A sealed box containing exactly one unit of required items (d, a, b, e) based on order attributes, with no unneeded items.
