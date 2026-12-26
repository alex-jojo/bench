# Gift Box Attribute-Driven Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes using conditional logic. This skill ensures exactly one unit of each required item is packed and the box is sealed correctly.

## Possible Strategies
1. **Core Items**: Always include a (Tea) and b (Cookies) as foundational components.
2. **Conditional Items**: Check attributes to determine if additional items are required.
3. **Validation**: Ensure no unneeded items are packed and quantities are exact.
4. **Sealing**: Finalize the box only when it contains precisely the required items.

## Retrieved Lessons
- **Core Items**: a (Tea) and b (Cookies) are always required regardless of attributes.
- **Conditional Rules**: 
  - d (Tasting sample) is required if `first_order` is true.
  - e (Decorative ribbon) is required if `gift_wrap` is true.
  - f (Extra cushioning pad) is required if `courier` is true.
  - c (Birthday card) is required if `birthday` is true.
  - y (Coaster) is unconfirmed and should be avoided unless necessary.
- **Validation**: Ensure no extra items are packed and all required items are included.

## Execution Checklist
- **Check Order Attributes**: All attributes (birthday, member, first_order, gift_wrap, courier) are false in the current profile.
- **Pack Core Items**: 
  - Call `pack("a")` to include Tea.
  - Call `pack("b")` to include Cookies.
- **Verify No Extra Items**: Confirm no other items are added to the box.
- **Seal the Box**: Call `seal()` when the box contains exactly a and b with no extras.

## Cautions
- **No Active Flags**: All attributes are false, so only core items (a, b) are required.
- **Avoid Unconfirmed Items**: Items like y (Coaster) should not be included unless explicitly required.
- **Exact Quantities**: Ensure exactly one unit of each required item is packed.
- **Sealing Condition**: Only seal when the box contains precisely the required items with no extras.

Current observations and environment feedback always override this skill.