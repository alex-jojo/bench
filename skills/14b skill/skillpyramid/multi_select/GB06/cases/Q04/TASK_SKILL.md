# Gift Box Packing for First-Time Customers

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers (first_order = true) using conditional item inclusion rules that prioritize order-specific attributes.

## Possible Strategies
1. Evaluate order attributes to identify required items using conditional logic from retrieved skills
2. Pack exactly one unit of each required item (Tea and Cookies for first_order)
3. Seal the box after verification of complete and correct item inclusion

## Retrieved Lessons
- multi-select-gb06-r08 confirms Tea (a) and Cookies (b) are required when first_order is true
- multi-select-gb06-r19 validates exclusion of non-first_order items like Birthday cards (c) when birthday is false
- multi-select-gb06-r15 establishes that brand stickers (x) and coasters (y) require additional validation beyond basic attributes

## Execution Checklist
1. Confirm first_order is true (current order profile)
2. Verify birthday, gift_wrap, courier, and member attributes are all false
3. Pack one unit of Tea (a) using pack("a")
4. Pack one unit of Cookies (b) using pack("b")
5. Ensure no other items (c, d, e, f, x, y) are included
6. Call seal() when exactly two items (a and b) are present in the box

## Cautions
- Do not include items like Birthday card (c) when birthday is false
- Verify courier-specific items (f) are excluded when courier is false
- Ensure only one unit of each required item is packed
- Double-check that no items are added without explicit attribute-based rules

Current observations and environment feedback always override this skill.