---
name: multi-select-gb12-r16
description: |
  Provisional Skill for Gift Box Packing using attribute-based inclusion
---

# Provisional Skill for Gift Box Packing

## Purpose
Pack gift boxes for specific order profiles while leveraging attribute-driven item inclusion and strict sealing validation.

## When to Use
When handling order profiles with known attributes (e.g., birthday: true, first_order: true, courier: true) where item inclusion must be validated through attribute checks and sealing requires exact item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with defined inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes are known | provides: item inclusion rules and sealing validation]
2. Apply the shared skill's attribute-based inclusion rules to determine required items for the current order profile.
3. Pack one unit of each required item using `pack(item)`.
4. Ensure no unneeded items are included in the box (per shared skill constraints).
5. Seal the box only when all required items are present and no extras exist using `seal()`.

## Verification
- Confirm item inclusion matches the shared skill's attribute-based rules.
- Validate that the box contains exactly one unit of every required item (per shared skill verification).
- Ensure `seal()` is called only after meeting all shared skill requirements.

## Constraints / Guardrails
- Rely solely on the shared skill's rules for item inclusion; do not add custom logic.
- Packing unneeded items invalidates the box (per shared skill guardrails).
- Sealing must occur only after the shared skill's validation passes.

## Output
A sealed box containing exactly one unit of every required item (as determined by the shared skill's attribute checks) and no unneeded items.
