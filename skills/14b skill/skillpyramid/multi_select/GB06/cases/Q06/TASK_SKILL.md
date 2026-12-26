# Gift Box Packing with Conditional Item Inclusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to a fixed policy that evaluates each shelf item against up to two order attributes (member, gift_wrap, etc.), ensuring exactly one unit of every required item is included.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes using the fixed policy.
2. Pack exactly one unit of each required item.
3. Seal the box when all required items are included.

## Retrieved Lessons
- **multi-select-gb06-r13**: If `gift_wrap: true`, include `e` (Decorative ribbon).
- **multi-select-gb06-r18**: If `member: true`, include `x` (Brand sticker).
- **multi-select-gb06-r15**: When `first_order: false`, include `a` (Tea) and `b` (Cookies).
- **multi-select-gb06-r16**: If `gift_wrap: true`, tentatively include `e` (Decorative ribbon).

## Execution Checklist
1. Confirm order attributes: `member: true`, `gift_wrap: true`, `first_order: false`, `birthday: false`, `courier: false`.
2. Pack `a` (Tea) and `b` (Cookies) due to `first_order: false`.
3. Pack `e` (Decorative ribbon) due to `gift_wrap: true`.
4. Pack `x` (Brand sticker) due to `member: true`.
5. Ensure no other items are included (e.g., `c`, `d`, `f`, `y` are not required by current attributes).
6. Seal the box when all required items are included.

## Cautions
- Do not assume items are required based on matching attribute names; strictly follow the fixed policy.
- Verify that no extra copies are added.
- Member status and gift wrap may influence item requirements but are not guarantees.

Current observations and environment feedback always override this skill.