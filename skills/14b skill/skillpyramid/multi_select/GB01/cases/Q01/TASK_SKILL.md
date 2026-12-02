# Gift Box Packing Policy for First-Time Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers (first_order: true) according to profile-specific rules, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Evaluate order attributes to determine required items
2. Pack one unit of each required item (a, b) based on first_order profile
3. Seal the box only when all required items are present with no extraneous items

## Retrieved Lessons
- multi-select-gb01-r20: For first-order profiles, items a (Tea) and b (Cookies) are required regardless of courier status
- multi-select-gb01-r15: Core rules for first-time orders confirm no additional items are needed when birthday, gift_wrap, and courier are false
- multi-select-gb01-r09: First_order: true triggers inclusion of a and b when gift_wrap is true, but this remains valid when gift_wrap is false

## Execution Checklist
1. Confirm first_order: true in the order attributes
2. Pack **a (Tea)** and **b (Cookies)** exactly once each
3. Verify no other items (c, d, e, f, x, y) are needed based on false attributes (birthday, gift_wrap, courier)
4. Seal the box when exactly two items (a and b) are present with no duplicates

## Cautions
- Do not add items c, e, or f as their inclusion depends on false attributes (birthday, gift_wrap, courier)
- Avoid adding items d, x, or y as they are not mentioned in any profile-specific rules for first_order: true
- Ensure no duplicate items are added beyond one unit of a and b
- Only use pack() for items a and b, then seal() when complete

Current observations and environment feedback always override this skill.