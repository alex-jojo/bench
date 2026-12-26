---
name: multi-select-gb12-r13
description: |
  Skill: Gift Box Packing Policy with attribute-based delegation
---

# Gift Box Packing Policy with Attribute-Based Inclusion

## Purpose
Delegate gift box packing decisions to a lower-level atomic skill that handles attribute-driven item inclusion and strict sealing validation.

## When to Use
When executing gift box packing tasks where item inclusion depends on attributes like `birthday`, `gift_wrap`, or `courier`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `gift_wrap`, etc.)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute-based inclusion required | provides: item inclusion and sealing validation]
2. Seal the box only after the delegated skill confirms all required items are present and no extras exist

## Verification
- Confirm the delegated skill has correctly included required items based on order attributes
- Ensure no unneeded items are present in the box (validated by the delegated skill)
- Validate that `seal()` is called only after the delegated skill confirms completion

## Constraints / Guardrails
- Rely entirely on the delegated skill for item inclusion logic
- Do not manually pack items outside of the delegated skill's validation
- Sealing must occur only after the delegated skill confirms the box is valid

## Output
A sealed box containing exactly one unit of every required item (as determined by the delegated skill) and no unneeded items.
