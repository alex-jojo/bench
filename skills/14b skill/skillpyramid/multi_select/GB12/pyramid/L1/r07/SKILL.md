---
name: multi-select-gb12-r07
description: |
  Gift-Packing Skill for Profile-04 with attribute-based delegation
---

# Gift-Packing Skill for Profile-04

## Purpose
Delegate attribute-driven item inclusion and sealing validation to a lower-level atomic skill, while maintaining profile-specific constraints.

## When to Use
When packing gift boxes for Profile-04 where `first_order` is true, and item inclusion depends on order attributes like `first_order` and `courier`.

## Inputs / Expected Context
- Order attributes (`first_order`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: order attributes are known | provides: strict item inclusion and sealing validation]
2. Confirm that the delegated skill includes **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** when `first_order` is true.
3. Verify that the delegated skill excludes **x (Brand sticker)** as it is never required.
4. Ensure the sealed box contains exactly one unit of each required item and no unneeded items.

## Verification
- Confirm that **a**, **b**, and **d** are included when `first_order` is true.
- Validate that **x** is excluded from the box.
- Ensure the box is sealed only after all required items are present and no extras exist.

## Constraints / Guardrails
- Rely solely on the delegated skill for item inclusion logic.
- Do not manually add or remove items after delegation.
- Ensure `first_order` is correctly evaluated before delegation.

## Output
A sealed box containing **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** when `first_order` is true, with no unneeded items like **x (Brand sticker)**.
