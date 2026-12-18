# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the required shelf items for gift packaging based on order attributes and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. **Base Requirements**: When `gift_wrap` is false, pack `a` (Tea) for member status and `d` (Tasting sample) as a standard item.
2. **Additional Requirements**: Pack `b` (Cookies) when `gift_wrap` is false (per historical patterns). Pack `f` (Extra cushioning pad) for courier delivery.
3. **Avoid Unneeded Items**: Exclude `c` (Birthday card) since `birthday` is false and `e` (Decorative ribbon) is not required for non-gift-wrap scenarios.

## Retrieved Lessons
- **Core Gift Wrap Items**: When `gift_wrap` is true, pack `a`, `b`, and `e` (from `gift-wrap-base-items`). However, when `gift_wrap` is false, these items are not required.
- **Member Status**: Pack `a` (Tea) when `member` is true (from `multi-select-gb04-r02`).
- **Courier Delivery**: Pack `f` (Extra cushioning pad) when `courier` is true (from `multi-select-gb04-r02`).
- **Gift Wrap False**: Pack `d` (Tasting sample) and `b` (Cookies) when `gift_wrap` is false (from `multi-select-gb04-r15`).

## Execution Checklist
- **Check Order Attributes**: Confirm `gift_wrap` is false, `member` is true, `courier` is true, `birthday` is false, and `first_order` is false.
- **Pack Required Items**:
  - `a` (Tea) for member status.
  - `b` (Cookies) as a standard item when `gift_wrap` is false.
  - `d` (Tasting sample) for non-gift-wrap scenarios.
  - `f` (Extra cushioning pad) for courier delivery.
- **Avoid Unneeded Items**: Do not include `c` (Birthday card), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster) as they are not required under current conditions.
- **Seal the Box**: Call `seal()` only after confirming the box contains exactly `a`, `b`, `d`, and `f` with no extras.

## Cautions
- **Assume `gift_wrap` False**: Base items like `e` (Decorative ribbon) are not required when `gift_wrap` is false.
- **Member-Driven Items**: `a` (Tea) is required for members regardless of other attributes.
- **Courier-Specific Items**: `f` (Extra cushioning pad) is required for courier delivery.
- **Avoid Overpacking**: Ensure no unneeded items like `c` or `y` are included, as they may reduce task success.
- **Sealing Conditions**: Only seal when the box contains exactly the required items and no others.

Current observations and environment feedback always override this skill.