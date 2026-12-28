# Gift Box Packing Skill for Profile-25

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box when complete.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine if it is required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-packing**: Determines item requirements based on order attributes.
- **multi-select-gb06-r04**: Confirms that `c` (Birthday card), `e` (ribbon), and `x` (brand sticker) are required when their respective attributes are true.
- **multi-select-gb06-r20**: Highlights that `a` (Tea) and `b` (Cookies) are required when `gift_wrap` is true, but this is not the case here.

## Execution Checklist
- Check each shelf item against the order attributes:
  - `a` (Tea): Not required (gift_wrap is false).
  - `b` (Cookies): Not required (gift_wrap is false).
  - `c` (Birthday card): Not required (birthday is false).
  - `d` (Tasting sample): Not required (no attribute links it).
  - `e` (Decorative ribbon): Not required (gift_wrap is false).
  - `f` (Extra cushioning pad): Not required (courier is false).
  - `x` (Brand sticker): Not required (courier is false).
  - `y` (Coaster): Not required (no attribute links it).
- Pack no items (none are required).
- Seal the box when it contains exactly one unit of each required item (none) and no others.

## Cautions
- Assumes attributes directly dictate item requirements; may need adjustments if policy differs from expected logic.
- No items are required in this case, so the box remains empty.
- Sealing is only allowed when the box contains exactly the required items (none in this case).