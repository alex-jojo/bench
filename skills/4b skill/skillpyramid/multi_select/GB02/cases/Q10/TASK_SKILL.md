# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items for a gift box based on order attributes (birthday, courier, member) and pack exactly one unit of each required item, then seal the box.

## Possible Strategies
1. Evaluate each shelf item against the order attributes (birthday, courier, member) to determine if it's required.
2. Use the fixed packing policy to select items that match up to two attributes.
3. Pack items based on explicit attribute conditions (e.g., birthday = true → Birthday card, member = true → Brand sticker).
4. Seal the box only when it contains exactly one unit of each required item and no extras.

## Retrieved Lessons
- **Gift-box-packing-policy**: Items are packed based on attribute conditions, sealed only when exactly one unit of each required item is present.
- **multi-select-gb02-r19**: Birthday card (c) is required when birthday = true.
- **multi-select-gb02-r09**: Brand sticker (x) is required when member = true.
- **multi-select-gb02-r15**: Cookies (b) are required when gift_wrap = false.
- **multi-select-gb02-r07**: Tea (a) is required when member = true.

## Execution Checklist
- **Check order attributes**: birthday = true, member = true, gift_wrap = false.
- **Pack a (Tea)**: Required when member is true.
- **Pack b (Cookies)**: Required when gift_wrap is false.
- **Pack c (Birthday card)**: Required when birthday is true.
- **Pack x (Brand sticker)**: Required when member is true.
- **Seal** the box only after confirming it contains exactly one unit of each required item (a, b, c, x) and no extras.

## Cautions
- Courier status (true) does not directly influence item selection in this profile.
- Ensure no extra items are packed (e.g., d, e, f, y are not required here).
- The fixed packing policy takes precedence over item-specific rules beyond the five attributes.
- Current observations and environment feedback always override this skill.