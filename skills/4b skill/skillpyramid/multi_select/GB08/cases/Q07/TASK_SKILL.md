# Attribute-Driven Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box based on the order attributes: courier: true, gift_wrap: true, birthday: false, member: false, first_order: false.

## Possible Strategies
1. Evaluate each shelf item against the order attributes to determine required items.
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-driven-gift-packing-policy**: Requires items based on order attributes (birthday, member, first_order, gift_wrap, courier).
- **multi-select-gb08-r14**: Required items for courier delivery include tasting sample (d) and extra cushioning (f).
- **multi-select-gb08-r02**: Extra cushioning (f) is required for courier delivery.
- **attribute-driven-gift-packing-policy**: Decorative ribbon (e) is required for gift_wrap: true, and coaster (y) is required for courier: true.

## Execution Checklist
1. **Check order attributes**: courier is true, gift_wrap is true, birthday is false, member is false, first_order is false.
2. **Determine required items**:
   - Tasting sample (d): required for courier: true.
   - Decorative ribbon (e): required for gift_wrap: true.
   - Extra cushioning (f): required for courier: true.
   - Coaster (y): required for courier: true.
3. **Pack items**:
   - Call `pack("d")`
   - Call `pack("e")`
   - Call `pack("f")`
   - Call `pack("y")`
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (d, e, f, y) and no others.

## Cautions
- Ensure no extra items are packed beyond the required ones.
- Verify that the sealed box contains exactly one unit of each required item.
- Current environment feedback always overrides this skill.