# Gift Box Packing Policy for Atomic Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, first_order) using a fixed store policy, then pack and seal the box.

## Possible Strategies
Evaluate each shelf item against the current order's attributes (birthday, first_order) to determine inclusion in the box, then pack and seal following the store's fixed policy.

## Retrieved Lessons
- **multi-select-gb10-r18**: Birthday cards (item `c`) are required when `birthday` is true. Tasting samples (item `d`) are required when `first_order` is true. Cookies (item `b`) are required when `gift_wrap` or `first_order` is true.
- **multi-select-gb10-r01**: Confirmed that items not explicitly tied to order attributes (e.g., `a`, `y`) should be excluded.
- **multi-select-gb10-r13**: Conditional evaluation of items based on specific attributes, avoiding inclusion of unconfirmed items.

## Execution Checklist
1. Check if `birthday` is true. If yes, pack item `c` (Birthday card) exactly once.
2. Check if `first_order` is true. If yes, pack item `d` (Tasting sample) exactly once and item `b` (Cookies) exactly once.
3. Do not pack items unrelated to the current order attributes (e.g., `a`, `e`, `f`, `x`, `y`).
4. Seal the box only when exactly one unit of each required item (`c`, `d`, `b`) is present and no extraneous items are included.

## Cautions
- Requires explicit policy rules for item-attribute relationships not provided in the task context.
- Assumes no conflicting attribute requirements (e.g., `gift_wrap` or `courier` being true).
- Excludes items not explicitly tied to the current order attributes (`birthday`, `first_order`).

Current observations and environment feedback always override this skill.