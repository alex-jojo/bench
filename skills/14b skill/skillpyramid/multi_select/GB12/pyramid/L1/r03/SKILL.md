---
name: multi-select-gb12-r03
description: |
  Provisional Skill for Gift Box Packing using attribute-based inclusion checks
---

# Provisional Skill for Gift Box Packing

## Purpose
Delegate attribute-driven item inclusion and sealing validation to a lower-level atomic skill, ensuring compliance with strict packing requirements.

## When to Use
When packing gift boxes where item inclusion depends on attributes like `gift_wrap`, `courier`, or `first_order`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`gift_wrap`, `courier`, `first_order`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. Evaluate order attributes to determine required items:
   - Check `gift_wrap`, `courier`, and `first_order` values
2. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes are evaluated | provides: item inclusion and sealing validation]
3. Confirm the sealed box contains exactly one unit of every required item and no extras

## Verification
- Validate that the shared skill was used to handle item inclusion and sealing
- Ensure the final box meets strict requirements (exactly one unit of required items, no extras)

## Constraints / Guardrails
- Do not manually add items to the box; rely on shared skill's rules
- Sealing must occur only after shared skill validation confirms compliance
- No unneeded items should be present in the box

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
