# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes like `birthday`, `gift_wrap`, `first_order`, `member`, and `courier`.

## Possible Strategies
1. Check order attributes: birthday=true, first_order=true, gift_wrap=true
2. Apply packing rules based on attribute combinations:
   - Include birthday card (c) for birthday=true
   - Add decorative ribbon (e) for gift_wrap=true
   - Add tasting sample (d) for first_order=true
   - Include cookies (b) for first_order=true
   - Add tea (a) for first_order=true
3. Verify no extra items (like coaster y) are included
4. Reserve one call to seal the box

## Retrieved Lessons
- Birthday card (c) is required when birthday is true
- Decorative ribbon (e) is required for gift wrapping
- Tasting sample (d) is required for first-time orders
- Cookies (b) are needed for first-time orders or gift wrapping
- Tea (a) is required for first-time orders, gift wrapping, or membership
- Coaster (y) is optional and not universally required

## Execution Checklist
- Confirm birthday is true: pack item c
- Confirm gift_wrap is true: pack item e
- Confirm first_order is true: pack item d
- Confirm first_order is true: pack item b
- Confirm first_order or gift_wrap is true: pack item a
- Verify no other items (like y) are added
- Reserve one call to execute seal()

## Cautions
- Do not include coaster (y) unless explicitly required by attribute combinations
- Ensure no item is packed more than once
- Seal only after confirming exactly one unit of each required item
- Avoid assuming requirements based on attribute names alone

Current observations and environment feedback always override this skill.