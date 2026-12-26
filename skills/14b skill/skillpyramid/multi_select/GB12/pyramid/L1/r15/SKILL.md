---
name: multi-select-gb12-r15
description: |
  Gift-Packing Skill (Provisional) with attribute-based inclusion delegation
---

# Gift-Packing Skill (Provisional) with Attribute Delegation

## Purpose
Handle gift box packing by delegating attribute-based item inclusion and sealing validation to a lower-level atomic skill.

## When to Use
When packing gift boxes where item inclusion depends on attributes like `birthday`, `courier`, and `first_order`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `courier`, `first_order`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. Evaluate order attributes to determine required items:
   - Include `c` (Birthday card) if `birthday` is true
   - Include `f` (Extra cushioning pad) if `courier` is true
2. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: attribute checks complete | provides: item inclusion and sealing validation]
3. Seal the box only after all required items are packed (no extra copies).

## Verification
- Confirm all required items are included (based on attribute checks)
- Ensure no unneeded items are present in the box
- Validate that `seal()` is called only when the box contains exactly one unit of each required item

## Constraints / Guardrails
- Items not covered by attribute rules must not be included
- Packing unneeded items invalidates the box
- Sealing must occur only after all required items are included and no extras exist

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items.
