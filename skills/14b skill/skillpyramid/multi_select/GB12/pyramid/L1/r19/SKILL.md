---
name: multi-select-gb12-r19
description: |
  Profile-02 Gift-Packing Skill with Delegated Attribute Checks
---

# Profile-02 Gift-Packing Skill with Delegated Attribute Checks

## Purpose
Execute gift-packing for Profile-02 using attribute-based item inclusion rules and strict sealing validation.

## When to Use
When processing Profile-02 orders where item inclusion depends on attributes like `member`, `first_order`, `gift_wrap`, and `courier`.

## Inputs / Expected Context
- Order attributes (`member`, `first_order`, `gift_wrap`, `courier`)
- Shelf items with known inclusion rules based on attributes
- Current box contents

## Workflow
1. [reuse skill: attribute-based-item-inclusion-checks-and-sealing | when: Profile-02 attributes | provides: attribute-driven item inclusion and sealing validation]
2. Validate that the box contains exactly the items required by Profile-02's attribute conditions.
3. Ensure no unneeded items are included (e.g., `c`, `e`, `f`, `x`, `y`).

## Verification
- Confirm all required items (based on Profile-02's attribute conditions) are included.
- Ensure no unneeded items are present in the box.
- Validate that `seal()` is called only when the box contains exactly one unit of each required item.

## Constraints / Guardrails
- Items not covered by Profile-02's attribute rules must not be included.
- Packing unneeded items invalidates the box.
- Sealing must occur only after all required items are included and no extras exist.

## Output
A sealed box containing exactly one unit of every required item (based on Profile-02's attribute conditions) and no unneeded items.
