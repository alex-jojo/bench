# Gift Box Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for this order and seal the box. The decision is based on order attributes: birthday, gift wrap, and member status.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes to determine if it is required.
2. Pack each required item exactly once.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy**: Defines conditions for each item based on order attributes.
- **multi-select-gb09-r05**: Confirms that birthday card (c) is required when gift wrap is true.
- **multi-select-gb09-r11**: Establishes that brand sticker (x) is required when member is true.

## Execution Checklist
1. Check if `birthday` is true (require `c`).
2. Check if `gift_wrap` is true (require `e`, `y`).
3. Check if `member` is true (require `x`).
4. Check if `birthday` or `first_order` is true (require `a`).
5. Check if `birthday` or `gift_wrap` is true (require `b`).
6. Ensure no extra items are packed (e.g., `d`, `f` are not required).
7. Pack each required item exactly once using `pack(item)`.
8. Seal the box only after confirming the box contains exactly the required items.

## Cautions
- Avoid packing unneeded items (e.g., `d`, `f`) as it results in 0 points.
- Verify that all required items are included based on the order attributes.
- Ensure the box is sealed only after meeting the exact packing criteria.
- The current order attributes: `birthday: true`, `gift_wrap: true`, `member: true`.

Current observations and environment feedback always override this skill.