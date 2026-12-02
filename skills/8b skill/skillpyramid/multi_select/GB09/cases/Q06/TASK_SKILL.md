# Gift Box Packing Rules Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for gift wrapping based on order attributes, pack exactly one unit of each required item, and seal the box.

## Possible Strategies
1. **Identify required items** based on the following rules:
   - **b (Cookies)**: Required if `member` is true (current profile: true)
   - **e (Decorative ribbon)**: Required if `gift_wrap` is true (current profile: true)
   - **y (Coaster)**: Required if `gift_wrap` is true (evidence from R11 and R02, though uncertain)
   - **f (Extra cushioning pad)**: Not required (courier is false)
   - **a (Tea), d (Tasting sample)**: Not required (first_order is false)
   - **c (Birthday card)**: Not required (birthday is false)
   - **x (Brand sticker)**: Never required

2. **Pack** items in any order, ensuring exactly one unit of each required item.

3. **Seal** the box when all required items are packed and no unneeded items are present.

## Retrieved Lessons
- **multi-select-gb09-r11**: Confirms `b` (Cookies) and `e` (Ribbon) are required for `member` and `gift_wrap` true.
- **multi-select-gb09-r02**: Suggests `y` (Coaster) may be required for `gift_wrap` true.
- **pack-f-if-courier**: Irrelevant (courier is false).
- **multi-select-gb09-r10**: Confirms `e` (Ribbon) is required for `gift_wrap` true.

## Execution Checklist
- **Check order attributes**: Confirm `gift_wrap: true`, `member: true`, `courier: false`.
- **Pack required items**:
  - Call `pack("b")` for Cookies (member is true)
  - Call `pack("e")` for Decorative ribbon (gift_wrap is true)
  - Call `pack("y")` for Coaster (gift_wrap is true, per R11/R02 evidence)
- **Verify box contents**: Ensure only `b`, `e`, and `y` are present (no extras, no omissions).
- **Call seal()**: Final step when all required items are packed.

## Cautions
- **Ambiguity with Coaster (y)**: Evidence is inconclusive; avoid adding unneeded items.
- **No overlap with courier**: `f` is not required.
- **Avoid overpacking**: Stick strictly to required items based on current attributes.
- **No first_order items**: `a` and `d` are excluded due to `first_order: false`.

Current observations and environment feedback always override this skill.