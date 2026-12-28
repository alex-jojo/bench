# Gift Box Packing for Birthday, First Order, and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with birthday: true, first_order: true, gift_wrap: true, member: true, and courier: true. The sealed box must contain exactly one unit of each required item and no other items.

## Possible Strategies
1. Identify required items based on order attributes (birthday, first_order, gift_wrap, member, courier).
2. Pack each required item once using the `pack(item)` command.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **multi-select-gb01-r18**: Birthday with gift wrap and first order requires `c (Birthday card)`, `e (Decorative ribbon)`, and `x (Brand sticker)`.
- **multi-select-gb01-r20**: First order with courier requires `a (Tea)`, `b (Cookies)`, and `f (Extra cushioning pad)`.
- **multi-select-gb01-r02**: Birthday and first order require `c (Birthday card)`, `a (Tea)`, `b (Cookies)`, and `f (Extra cushioning pad)`.

## Execution Checklist
- **Pack** `a` (Tea) if `first_order` is true.
- **Pack** `b` (Cookies) if `first_order` is true.
- **Pack** `c` (Birthday card) if `birthday` is true.
- **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
- **Pack** `f` (Extra cushioning pad) if `courier` is true.
- **Pack** `x` (Brand sticker) if `member` is true.
- **Seal** the box only after confirming exactly one unit of each required item is present and no other items are included.

## Cautions
- Do not pack extra items like `d (Tasting sample)` or `y (Coaster)` unless explicitly required by the policy.
- Verify that all required items are included based on the attributes. For example, `e` is required for `gift_wrap`, and `x` is required for `member`.
- The sealed box must contain exactly one unit of each required item and no other items. Any deviation results in `task_success: false`.
- The order of packing is unrestricted, but ensure all required items are packed before sealing.