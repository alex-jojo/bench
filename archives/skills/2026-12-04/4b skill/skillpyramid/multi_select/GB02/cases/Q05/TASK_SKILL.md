# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on the order's boolean attributes and seal the box when all required items are packed.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes (birthday, member, first_order, gift_wrap, courier).
2. Include items that are required according to the fixed packing policy, which is determined by the attributes.
3. Ensure exactly one unit of each required item is packed.
4. Seal the box only when the box contains exactly one unit of every required item and no others.

## Retrieved Lessons
- Use boolean attributes to determine item inclusion (gift-packing-based-on-order-attributes).
- Pack items based on the fixed policy, which may vary by profile (multi-select-gb02-r04, multi-select-gb02-r17).
- Ensure exactly one unit of each required item is packed (gift-packing-based-on-order-attributes).

## Execution Checklist
- Check the order's attributes: birthday, member, first_order, gift_wrap, courier.
- For each shelf item, determine if it is required based on the attributes.
- Pack the required items exactly once using `pack(item)`.
- Seal the box using `seal()` only when the box contains exactly one unit of every required item and no others.

## Cautions
- Do not pack items that are not required based on the attributes.
- Ensure no extra copies of required items are packed.
- Only seal the box when the box contains exactly one unit of every required item.
- Current observations and environment feedback always override this skill.