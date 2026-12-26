---
name: multi-select-gb12-r11
description: |
  Provisional Skill: Gift Box Packing Policy using attribute-based inclusion checks
---

# Gift Box Packing Policy with Attribute-Driven Inclusion

## Purpose
Apply attribute-based item inclusion rules and strict sealing validation for gift box packing, delegating to a lower-level atomic skill for execution.

## When to Use
When packing gift boxes where item inclusion depends on attributes like `birthday`, `gift_wrap`, `first_order`, or `courier`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute checks needed | provides: item inclusion and sealing validation]
2. Confirm that the box contains exactly one unit of every required item (based on order attributes) and no unneeded items.

## Verification
- Ensure the reused skill correctly identified and packed required items based on order attributes
- Validate that the box contains no unneeded items
- Confirm that `seal()` was called only after all required items were included and no extras existed

## Constraints / Guardrails
- Rely on the reused skill's constraints for item inclusion rules
- Do not manually add or remove items after delegation
- Sealing must occur only after the reused skill completes its validation

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
