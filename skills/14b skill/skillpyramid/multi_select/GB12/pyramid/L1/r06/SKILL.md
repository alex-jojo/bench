---
name: multi-select-gb12-r06
description: |
  Gift packing with attribute-based delegation to lower-level inclusion checks
---

# Gift Packing with Attribute-Based Item Inclusion

## Purpose
Delegate attribute-driven item inclusion and sealing validation to a lower-level atomic skill, ensuring compliance with strict packing requirements.

## When to Use
When packing gift boxes where item inclusion depends on attributes like `birthday`, `gift_wrap`, or `courier`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute checks required | provides: item inclusion and sealing validation]
2. Confirm the sealed box contains exactly one unit of every required item (based on order attributes) and no unneeded items

## Verification
- Ensure the reused skill correctly identified and packed required items
- Validate that `seal()` was called only after all required items were included and no extras existed

## Constraints / Guardrails
- Do not override the lower-level skill's item inclusion logic
- Sealing must occur only after the lower-level skill completes its validation

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
