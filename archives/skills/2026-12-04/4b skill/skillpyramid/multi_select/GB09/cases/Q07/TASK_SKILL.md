# Pack Gift Based on Order Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a gift based on the order's birthday, first_order, and gift_wrap attributes, then seal the box.

## Possible Strategies
1. Identify required items using the order attributes (birthday, first_order, gift_wrap).
2. Pack each required item once using the `pack(item)` tool.
3. Seal the box with `seal()` after confirming all required items are included.

## Retrieved Lessons
- **First_order and gift_wrap**: When both are true, include items like "Birthday card" (c), "Decorative ribbon" (e), and "Extra cushioning pad" (f).
- **Birthday occasion**: Include "Birthday card" (c) when birthday is true.
- **Gift wrapping**: Include "Decorative ribbon" (e) and "Extra cushioning pad" (f) when gift_wrap is true.

## Execution Checklist
1. Check if "Birthday card" (c) is required due to birthday being true.
2. Check if "Decorative ribbon" (e) is required due to gift_wrap being true.
3. Check if "Extra cushioning pad" (f) is required due to gift_wrap being true.
4. Check if "Tea" (a), "Cookies" (b), and "Tasting sample" (d) are required due to first_order being true.
5. Pack each identified item once using `pack(item)`.
6. Confirm the box contains exactly one unit of each required item.
7. Call `seal()` to finalize the box.

## Cautions
- Do not add extra items not required by the attributes.
- Ensure all required items are packed once; avoid multiple packs of the same item.
- Only call `seal()` when the box contains exactly the required items.
Current observations and environment feedback always override this skill.