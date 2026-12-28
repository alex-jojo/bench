# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines required items based on order attributes and seals the box when exactly one unit of each required item is packed.

## Possible Strategies
- Evaluate each shelf item against order attributes (birthday, member, first_order, gift_wrap, courier) to determine if it is required.
- Pack exactly one unit of each required item.
- Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Determines required items based on order attributes and seals when exactly one unit of each is packed.
- **multi-select-gb12-r15**: In the current profile (all attributes false), items like c (Birthday card), e (Decorative ribbon), x (Brand sticker), and y (Coaster) are not required. Items a (Tea) and b (Cookies) are included but not tied to any attributes.
- **multi-select-gb12-r17**: Confirms that items c and e are required when their respective attributes are true. In this profile, since all attributes are false, these items are not required.
- **multi-select-gb12-r02**: Indicates that items a and b are required when first_order is true, but this profile has first_order as false.
- **multi-select-gb12-r03**: Shows that items a and b are required when first_order is true, but this profile has first_order as false.

## Execution Checklist
- Check order attributes: birthday, member, first_order, gift_wrap, courier. All are false in this profile.
- Determine required items based on attributes. Since all attributes are false, no items are required.
- Pack exactly one unit of each required item (none in this case).
- Seal the box when the box contains exactly one unit of each required item (none, so the box is empty).

## Cautions
- Assumes fixed packing policy; may require adjustments if attributes interact non-linearly.
- If no items are required, the box remains empty, and sealing is done.
- Ensure that no extra items are packed beyond required ones.
- The sealed box must contain exactly one unit of each required item. If no items are required, the box is empty, which meets the criteria.