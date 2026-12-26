---
name: multi-select-gb06-r16
description: |
  Skill: Gift Box Packing Policy (Profile-17) with conditional logic
---

# Gift Box Packing Policy (Profile-17)

## Purpose
Execute gift box packing for order profiles with explicit conditional item inclusion rules

## When to Use
When processing orders with known attributes (birthday, courier, etc.) that require conditional item inclusion

## Inputs / Expected Context
- Order attributes (`birthday`, `courier`, `first_order`, etc.)
- Shelf item definitions (item ID to name mapping)
- [reuse skill: conditional-item-inclusion | when: pre-packing evaluation | provides: item inclusion rules]

## Workflow
1. Evaluate order attributes using conditional-item-inclusion to determine required items
2. Pack `c` (Birthday card) if `birthday` is true (confirmed by conditional rules)
3. Include items identified by conditional-item-inclusion (e.g., `e` for gift_wrap, `f` for courier)
4. Do not assume other items (e.g., `d`, `x`, `y`) are required unless explicitly confirmed by conditional rules
5. Verify final box contains exactly one unit of every required item from conditional-item-inclusion

## Verification
- Confirm item inclusion matches conditional-item-inclusion output
- Ensure no items are packed without explicit attribute-based rules
- Validate box contains exactly one unit of each required item

## Constraints / Guardrails
- This skill depends on conditional-item-inclusion for core logic
- Does not handle complex attribute combinations beyond what's defined
- Items like `d`, `x`, and `y` require additional validation for inclusion

## Output
A sealed gift box containing exactly one unit of every item required by conditional-item-inclusion for the current order attributes
