# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Provides a high-level framework for determining which gift items to pack based on order attributes and enforcing correct sealing procedures.

## Possible Strategies
Evaluate each shelf item against order attributes to determine if it is required. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- Items are required according to at most two of the five attributes.
- Use the following attribute mappings:
  - a (Tea): member, first_order, gift_wrap
  - b (Cookies): member, first_order, gift_wrap
  - c (Birthday card): birthday
  - d (Tasting sample): gift_wrap, courier
  - e (Decorative ribbon): gift_wrap
  - f (Extra cushioning pad): courier
  - x (Brand sticker): member, courier
  - y (Coaster): courier

## Execution Checklist
1. Check each shelf item against order attributes:
   - a: required if member, first_order, or gift_wrap is true
   - b: required if member, first_order, or gift_wrap is true
   - c: required if birthday is true
   - d: required if gift_wrap and courier are true
   - e: required if gift_wrap is true
   - f: required if courier is true
   - x: required if member or courier is true
   - y: required if courier is true
2. Pack items that meet their required conditions.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Cautions
- Policy is fixed; ensure no extra items are packed.
- Over-packing or under-packing results in task failure.
- Items must be required by at most two attributes.
- Sealing is only allowed when the box meets the exact requirements.
- No item can be removed once packed.
- All packing decisions must follow the attribute-based rules.

Current observations and environment feedback always override this skill.