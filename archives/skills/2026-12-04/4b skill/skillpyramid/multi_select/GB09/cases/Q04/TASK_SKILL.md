# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply the fixed packing policy to pack exactly one unit of each required shelf item based on order attributes and seal the box when complete.

## Possible Strategies
1. Identify required items using order attributes (birthday, member, first_order, gift_wrap, courier).
2. Pack one unit of each required item.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Confirms that gift_wrap true requires e (Decorative ribbon), x (Brand sticker), and y (Coaster).
- **multi-select-gb09-r02**: Indicates that when gift_wrap is true, e, x, y are required in this profile.
- **multi-select-gb09-r06**: Notes that courier true requires f (Extra cushioning pad), but courier is false here.

## Execution Checklist
1. **Check order attributes**: birthday=false, member=false, first_order=false, gift_wrap=true, courier=false.
2. **Identify required items**: 
   - gift_wrap true → e (Decorative ribbon), x (Brand sticker), y (Coaster).
3. **Pack items**: 
   - Call `pack("e")` to add Decorative ribbon.
   - Call `pack("x")` to add Brand sticker.
   - Call `pack("y")` to add Coaster.
4. **Seal the box**: Call `seal()` after confirming exactly one unit of each required item (e, x, y) and no others.

## Cautions
- Assumes fixed packing policy applies to all orders.
- Avoid packing items not explicitly required by attributes (e.g., f, a, b, c, d).
- Ensure no extra items are included; sealing must occur only after all required items are packed.
- Current observations and environment feedback always override this skill.