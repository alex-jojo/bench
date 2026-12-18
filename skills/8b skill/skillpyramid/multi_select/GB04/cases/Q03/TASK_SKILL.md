# Gift Box Packing Skill (Profile-06)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required items for a gift box based on the customer's profile attributes (birthday, first_order, member) when gift wrapping is not requested.

## Possible Strategies
1. **Base Requirements**: When `gift_wrap` is false, pack `a` (Tea) and `b` (Cookies) for `first_order` and `member` status.
2. **Additional Items**: Include `d` (Tasting sample) for `first_order` when `gift_wrap` is false.
3. **Avoid Unneeded Items**: Exclude `c` (Birthday card), `e` (Ribbon), `f` (Cushioning), `x` (Sticker), and `y` (Coaster) as they are not required under these conditions.
4. **Sealing**: Confirm all required items are included before sealing the box.

## Retrieved Lessons
- **Core Requirements**: When `gift_wrap` is false, `a` (Tea) and `b` (Cookies) are required for `first_order` and `member` status (from `multi-select-gb04-r15` and `multi-select-gb04-r02`).
- **Tasting Sample**: `d` (Tasting sample) is required for `first_order` when `gift_wrap` is false (from `multi-select-gb04-r15`).
- **Exclusion of Unneeded Items**: Avoid including `c`, `e`, `f`, `x`, and `y` as they are not required under these conditions (from `multi-select-gb04-r01` and `multi-select-gb04-r20`).

## Execution Checklist
- **State Check 1**: Confirm `gift_wrap` is false, `birthday` is true, `first_order` is true, and `member` is true.
- **Action 1**: Pack `a` (Tea) for `first_order` and `member` status.
- **Action 2**: Pack `b` (Cookies) for `first_order` status.
- **Action 3**: Pack `d` (Tasting sample) for `first_order` when `gift_wrap` is false.
- **State Check 2**: Verify the box contains exactly `a`, `b`, and `d` with no extras.
- **Action 4**: Seal the box after confirming all required items are included.

## Cautions
- **Avoid Overpacking**: Do not include `c`, `e`, `f`, `x`, or `y` as they are not required under these conditions.
- **Profile Dependency**: This skill is specific to the observed profile (`birthday: true`, `first_order: true`, `member: true`, `gift_wrap: false`). Adjustments may be needed for different profiles.
- **Sealing Condition**: Only call `seal()` when the box contains exactly the required items with no omissions or extras.

Current observations and environment feedback always override this skill.