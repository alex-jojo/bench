# Gift Box Packing Decision Guide

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items are required for a gift box based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack one unit of each required item using `pack(item)`
3. Seal the box with `seal()` when all required items are included and no extras exist

## Retrieved Lessons
- **Birthday card (c):** Required only if `birthday` is true (current value: false)
- **Decorative ribbon (e) & Coaster (y):** Required only if `gift_wrap` is true (current value: false)
- **Extra cushioning pad (f):** Required only if `courier` is true (current value: false)
- **Cookies (b) & Tea (a):** Required only if `first_order` is true (current value: false)
- **Brand sticker (x):** Required only if `member` is true (current value: false)
- **Tasting sample (d):** Conditional requirement tied to `gift_wrap` (current value: false)

## Execution Checklist
- **Verify order attributes:** All flags are false (`birthday`: false, `gift_wrap`: false, `courier`: false, `first_order`: false, `member`: false)
- **Confirm requirements:** No items are required due to false attributes
- **Final action:** Call `seal()` with empty box (0 items packed)

## Cautions
- Do not pack items when their required conditions are not met
- Always verify attribute values before item selection
- Sealing with an empty box is valid when no items are required
- No extra calls needed since the box is already empty

Current observations and environment feedback always override this skill.