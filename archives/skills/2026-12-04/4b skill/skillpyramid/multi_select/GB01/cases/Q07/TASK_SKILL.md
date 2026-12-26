# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute gift packing based on order attributes (member, first_order, birthday, gift_wrap, courier) and seal the box when complete.

## Possible Strategies
1. Check order attributes to determine required items.
2. Pack exactly one unit of each required item.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- Use order attributes to determine required items.
- Pack each required item once.
- Seal the box when complete.

## Execution Checklist
- Check order attributes: birthday, member, first_order, gift_wrap, courier.
- For each shelf item, determine if it is required based on attributes:
  - a (Tea): Required if gift_wrap is true.
  - b (Cookies): Required if gift_wrap is true.
  - d (Tasting sample): Required if gift_wrap and courier are true.
  - e (Decorative ribbon): Required if gift_wrap is true.
  - f (Extra cushioning pad): Required if courier is true.
  - x (Brand sticker): Required if courier is true.
- Pack each required item once using `pack(item)`.
- Seal the box using `seal()` when all required items are packed.

## Cautions
- Assumes fixed packing policy; overrides environment feedback if conflicting.
- Ensure no extra items are packed.
- Reserve one call for sealing.
Current observations and environment feedback always override this skill.