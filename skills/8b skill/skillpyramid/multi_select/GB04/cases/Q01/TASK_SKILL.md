# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift wrapping based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Evaluate order attributes to identify required items
2. Pack exactly one unit of each required item
3. Seal the box with no extra or missing items

## Retrieved Lessons
- When `gift_wrap` is false, no items are required (per gift-wrap-base-items and multi-select-gb04-r20)
- Birthday and first_order conditions only add items when their attributes are true
- The box must contain exactly the required items with no extras

## Execution Checklist
- Check order attributes: `gift_wrap` is false, so no base items required
- Confirm no additional conditions (birthday/first_order) are true
- Call `seal()` directly since no items need to be packed
- Ensure the box remains empty and the status is sealed

## Cautions
- Do not pack any items when `gift_wrap` is false
- Sealing an empty box is valid when no items are required
- Avoid adding unneeded items like `c`, `d`, `f`, `x`, or `y` when conditions are not met

Current observations and environment feedback always override this skill.