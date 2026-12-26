# Gift Box Packing for Member with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a member with gift wrapping enabled, based on order attributes.

## Possible Strategies
1. **Identify required items** based on `member` and `gift_wrap` attributes.
2. **Pack** the required items one unit each.
3. **Seal** the box only after confirming it contains exactly the required items and no extras.

## Retrieved Lessons
- **multi-select-gb03-r13**: When `member` and `gift_wrap` are true, required items include `a` (Tea), `b` (Cookies), and `e` (Decorative ribbon).
- **multi-select-gb03-r16**: For `member` true and `courier` false, `a` and `b` are required, but `d` (Tasting sample) is not.
- **multi-select-gb03-r11**: `e` (Decorative ribbon) is required when `gift_wrap` is true.

## Execution Checklist
- **Check** if `member` is true and `gift_wrap` is true.
- **Pack** `a`, `b`, and `e` if the above conditions are met.
- **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- This skill assumes `birthday` is false (as per current order attributes) and `courier` is false.
- If environment feedback contradicts expected outcomes (e.g., additional items are required), adjust packing accordingly.
- Avoid packing unneeded items like `c` (Birthday card), `d` (Tasting sample), `f` (Extra cushioning pad), `x` (Brand sticker), or `y` (Coaster) unless explicitly required by other attributes.