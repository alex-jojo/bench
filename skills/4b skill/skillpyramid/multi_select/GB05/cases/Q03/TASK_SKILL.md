# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift box packing based on order attributes (birthday, member, first_order, courier, gift_wrap).

## Possible Strategies
Evaluate each shelf item against the order's attributes to determine if it is required. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Use attribute-driven logic for item inclusion.
- **multi-select-gb05-r05**: Items are required based on specific attribute conditions.
- **multi-select-gb05-r15**: Items like coaster (y) are required if courier is false.

## Execution Checklist
1. **Check Attributes**: 
   - birthday: true → pack `c` (Birthday card).
   - member: true → pack `x` (Brand sticker).
   - first_order: true → pack `a` (Tea), `b` (Cookies).
   - courier: false → pack `y` (Coaster).
   - gift_wrap: false → do not pack `e` (Ribbon), `d` (Tasting sample), `f` (Extra cushioning pad).

2. **Pack Required Items**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("c")`
   - Call `pack("x")`
   - Call `pack("y")`

3. **Seal Box**:
   - Call `seal()` after confirming the box contains exactly one unit of each required item and no extras.

## Cautions
- Ensure items are only packed if they match the required attributes.
- Do not assume items are needed based on name alone.
- Verify that the sealed box matches the required items derived from attributes.
- Current observations and environment feedback always override this skill.