# Gift Box Packing Policy Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack and seal a gift box with exactly one unit of each required item based on order attributes: courier (true), gift_wrap (true), and first_order (false).

## Possible Strategies
1. **Evaluate required items** based on order attributes:
   - **e (Decorative ribbon)**: Required when `gift_wrap` is true.
   - **x (Brand sticker)**: Required when `courier` is true.
   - **d (Tasting sample)**: Required when `courier` is true.
   - **a (Tea), b (Cookies), c (Birthday card), f (Extra cushioning pad), y (Coaster)**: Not required in this profile.

2. **Pack** items based on the determined requirements, ensuring no extra items are included.

3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-box-packing-policy-framework**: Confirms e, x, and d are required for this profile.
- **multi-select-gb12-r20**: Validates e and x as required for courier and gift_wrap.
- **multi-select-gb12-r01**: Confirms d is required for courier.

## Execution Checklist
- **Check order attributes**: courier = true, gift_wrap = true, first_order = false.
- **Determine required items**: e, x, d.
- **Pack each required item once**: `pack("e")`, `pack("x")`, `pack("d")`.
- **Seal the box** after confirming no extra items and exactly one unit of each required item.

## Cautions
- **No extra items**: Ensure only e, x, d are packed.
- **No item removal**: Once packed, items cannot be removed.
- **Sealing condition**: Only seal when the box contains exactly one unit of each required item.
- **Action space constraints**: Commands like `pack()` and `seal()` are assumed valid based on the task context, even if not explicitly listed in the action space.

Current observations and environment feedback always override this skill.