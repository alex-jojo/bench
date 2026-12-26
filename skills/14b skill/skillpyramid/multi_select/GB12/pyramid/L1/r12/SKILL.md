---
name: multi-select-gb12-r12
description: |
  Profile-12 Gift-Packing Skill with Attribute-Driven Inclusion
---

# Profile-12 Gift-Packing with Attribute-Based Inclusion

## Purpose
Delegate item inclusion and sealing validation to a lower-level atomic skill that enforces attribute-based rules and strict sealing requirements.

## When to Use
When processing gift-packing requests for Profile-12 where item inclusion depends on attributes like `gift_wrap`, `courier`, or `first_order`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
[reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute-driven packing | provides: strict item inclusion and sealing validation]
1. Evaluate order attributes to determine required items using the delegated atomic skill.
2. Allow the atomic skill to handle packing decisions and sealing validation.
3. Confirm that the atomic skill's output meets the strict sealing requirements (exactly one unit of required items, no extras).

## Verification
- Confirm the atomic skill's verification steps: all required items are included based on attributes, no unneeded items are present, and sealing occurs only when conditions are met.

## Constraints / Guardrails
- Do not manually override item inclusion rules enforced by the atomic skill
- Sealing must only occur after the atomic skill validates the box contents
- Maintain dependency on the atomic skill for attribute interpretation

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items, as validated by the delegated atomic skill.
