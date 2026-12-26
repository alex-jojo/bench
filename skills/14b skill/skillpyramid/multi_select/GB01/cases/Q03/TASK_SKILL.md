# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items based on order attributes: `birthday`, `first_order`, and `member`.

## Possible Strategies
Evaluate each shelf item against the packing policy's conditional rules using the `conditional-item-inclusion` skill for atomic logic, then pack and seal the box with exactly one unit of each required item.

## Retrieved Lessons
- **conditional-item-inclusion**: Provides atomic logic for evaluating item inclusion based on order attributes.
- **multi-select-gb01-r12**: Implements gift box packing policy with conditional item inclusion, including packing `a` (Tea) and `b` (Cookies) when `first_order` and `member` are true.
- **multi-select-gb01-r13**: Contains provisional logic for conditional item inclusion in gift boxes, including packing `a`, `b`, and `d` when `first_order` is true.

## Execution Checklist
1. Check if `birthday` is true. If yes, pack one unit of `c` (Birthday card).
2. Check if `first_order` and `member` are both true. If yes, pack one unit each of `a` (Tea) and `b` (Cookies).
3. Ensure no other items are packed (e.g., `d`, `e`, `f`, `x`, `y` are not required for this order profile).
4. Seal the box only when all required items are present and no unneeded items are included.

## Cautions
- Do not assume item requirements based on item names; strictly follow the packing policy's conditional rules.
- Verify that each item's inclusion is based on at most two order attributes.
- Ensure the box is sealed only when all required items are present with no duplicates.

Current observations and environment feedback always override this skill.