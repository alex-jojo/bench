---
name: multi-select-gb12-r08
description: |
  Gift-Packing Skill (Provisional) with attribute-based inclusion delegation
---

# Gift-Packing Skill (Provisional)

## Purpose
Delegate attribute-driven item inclusion and strict sealing validation to a lower-level atomic skill, ensuring compliance with order-specific rules.

## When to Use
When packing gift boxes where item inclusion depends on attributes like `birthday`, `member`, `first_order`, `gift_wrap`, or `courier`, and sealing requires precise item counts.

## Inputs / Expected Context
- Order attributes (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes are known | provides: item inclusion validation and sealing]
2. Verify that the atomic skill has included all required items (e.g., `c` for `birthday`, `e` for `gift_wrap`, `f` for `courier`, `a`/`b` for `first_order`) and excluded unneeded items.
3. Confirm the box contains exactly one unit of each required item with no extras before sealing.

## Verification
- Confirm the atomic skill's validation has been executed successfully.
- Ensure no unneeded items are present in the box.
- Validate that `seal()` is called only after the atomic skill's inclusion rules are satisfied.

## Constraints / Guardrails
- Rely entirely on the atomic skill for item inclusion logic.
- Packing unneeded items invalidates the box.
- Sealing must occur only after the atomic skill's validation confirms compliance.

## Output
A sealed box containing exactly one unit of every required item (based on order attributes) and no unneeded items, as validated by the atomic skill.
