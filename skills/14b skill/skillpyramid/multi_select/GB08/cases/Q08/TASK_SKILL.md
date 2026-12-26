# Gift Box Packing for Courier First-Order with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for first-time customers using courier delivery with gift wrapping, including required items based on observed rules.

## Possible Strategies
Determine required items based on courier delivery, first_order status, and gift_wrap requirements. Include extra cushioning pad for courier and decorative ribbon for gift wrap. Seal the box after packing required items.

## Retrieved Lessons
- **multi-select-gb08-r09**: Include extra cushioning pad (item f) when courier is true.
- **multi-select-gb08-r11**: Pack Tea (a) when first_order is true and Cookies (b) when gift_wrap is true.
- **multi-select-gb08-r19**: Confirm first_order triggers item a (Tea) and gift_wrap triggers item b (Cookies).

## Execution Checklist
1. Check if `first_order` is true → pack item a (Tea) once.
2. Check if `gift_wrap` is true → pack item b (Cookies) once and item e (Decorative ribbon) once.
3. Check if `courier` is true → pack item f (Extra cushioning pad) once.
4. Ensure no other items are packed (c, d, x, y).
5. Call seal() only when exactly one unit of a, b, e, and f are present.

## Cautions
- Do not assume additional items are required based on first_order status without explicit policy support.
- Verify that no items are added beyond those explicitly required by courier and gift wrap attributes.
- Courier cushioning logic is strictly conditional on `courier: true`.

Current observations and environment feedback always override this skill.