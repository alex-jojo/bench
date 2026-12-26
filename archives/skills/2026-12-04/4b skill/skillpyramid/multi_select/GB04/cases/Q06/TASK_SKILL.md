# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on the order's attributes (member and gift_wrap), ensuring no extra items are included.

## Possible Strategies
1. Evaluate the order attributes to determine required items:
   - If `member` is true, include `x` (Brand sticker).
   - If `gift_wrap` is true, include `e` (Decorative ribbon).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-box-packing-pattern**: Confirms that items are required based on up to two attributes.
- **multi-select-gb04-r19**: Indicates that `x` (Brand sticker) is required when `member` is true, even if `first_order` is false.
- **multi-select-gb04-r01**: Highlights that `e` (Decorative ribbon) is required when `gift_wrap` is true.

## Execution Checklist
- **Check attributes**: Confirm `member` is true and `gift_wrap` is true.
- **Pack required items**:
  - Call `pack("x")` to include the Brand sticker (required for member status).
  - Call `pack("e")` to include the Decorative ribbon (required for gift wrapping).
- **Verify box contents**: Ensure the box contains only `x` and `e` (no extra items).
- **Seal the box**: Call `seal()` only after confirming the box has exactly one unit of each required item.

## Cautions
- **Avoid extra items**: Do not pack items like `a` (Tea), `b` (Cookies), or `y` (Coaster) if they are not required by the attributes.
- **Attribute dependencies**: If `first_order` or `courier` were true, additional items might be required, but they are not applicable here.
- **Sealing constraints**: Sealing is only allowed when the box contains exactly one unit of each required item and no others.