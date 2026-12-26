# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift Box Packing with Conditional Item Selection based on order attributes (birthday, courier, member).

## Possible Strategies
Evaluate each shelf item against the current order's attributes (birthday, courier, member) to determine inclusion based on the store's fixed policy requiring items according to up to two attributes. Pack exactly one unit of each required item, then seal.

## Retrieved Lessons
- **multi-select-gb04-r02**: Confirmed that when `member` is true and `first_order` is false, items `a` (Tea) and `b` (Cookies) are required.
- **multi-select-gb04-r14**: Confirmed that `c` (Birthday card) is always required when `birthday` is true.
- **multi-select-gb04-r04**: Confirmed that `f` (Extra cushioning pad) is required when `courier` is true.
- **multi-select-gb04-r10**: Excluded `d` (Tasting sample) as it earned 0 points in similar profiles.

## Execution Checklist
1. Check if `member` is true and `first_order` is false. If yes, pack `a` (Tea) and `b` (Cookies).
2. Check if `birthday` is true. If yes, pack `c` (Birthday card).
3. Check if `courier` is true. If yes, pack `f` (Extra cushioning pad).
4. Exclude all other items (`d`, `e`, `x`, `y`) as they are not required under this profile.
5. Seal the box only when exactly one unit of `a`, `b`, `c`, and `f` are present and no other items.

## Cautions
- Do not assume item requirements based on item names alone (e.g., "Birthday card" is not automatically required unless `birthday` is true).
- Must strictly follow the store's policy (not everyday expectations).
- Verify attribute dependencies for each item individually.
- Ensure no duplicate items in final box.
- Current observations and environment feedback always override this skill.