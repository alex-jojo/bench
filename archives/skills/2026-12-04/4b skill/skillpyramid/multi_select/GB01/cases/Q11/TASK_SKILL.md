# Gift Packing Policy Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which gift items to pack based on order attributes (member, gift_wrap, courier) and enforce correct sealing procedures.

## Possible Strategies
1. Evaluate each shelf item against order attributes to determine if it's required.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **member is true**: Require items a (Tea) and b (Cookies).
- **gift_wrap is true**: Require item e (Decorative ribbon).
- **courier is true**: Require item f (Extra cushioning pad).
- **birthday is false**: Do not include item c (Birthday card).
- **first_order is false**: Do not include items a, b, or c based on first_order attributes.
- **Items d, x, y**: Never required in this profile.

## Execution Checklist
1. Confirm order attributes: member=true, gift_wrap=true, courier=true, birthday=false, first_order=false.
2. Pack items a (Tea), b (Cookies), e (Decorative ribbon), and f (Extra cushioning pad).
3. Ensure no extra items are packed (d, x, y are not required).
4. Call `seal()` only after all required items are packed and no others are present.

## Cautions
- Avoid packing items not required by the attributes (e.g., c, d, x, y).
- Ensure each required item is packed exactly once.
- Do not seal the box until all required items are packed and no extras are present.
- Current observations and environment feedback always override this skill.