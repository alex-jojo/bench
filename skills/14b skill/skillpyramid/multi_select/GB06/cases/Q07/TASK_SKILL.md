# Gift Box Policy Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, member, first_order, gift_wrap, courier) using a fixed conditional policy.

## Possible Strategies
1. Evaluate each shelf item against the packing policy's conditional rules using up to two order attributes
2. Pack exactly one unit of each required item based on attribute evaluation
3. Seal the box when all required items are included

## Retrieved Lessons
- multi-select-gb06-r13: Conditional first-order item reuse logic shows that a, b, d are included when first_order: true
- multi-select-gb06-r16: Conditional first-order item inclusion patterns indicate a, b, d are required when first_order: true
- multi-select-gb06-r18: Reused first-order logic confirms a, b, d are included when first_order: true and x is included when member: true

## Execution Checklist
1. Confirm current order attributes: birthday=true, member=true, first_order=false, gift_wrap=true, courier=false
2. Evaluate item inclusion based on policy:
   - c (Birthday card): Required when birthday=true
   - e (Decorative ribbon): Required when gift_wrap=true
   - x (Brand sticker): Required when member=true
   - a (Tea), b (Cookies), d (Tasting sample): Only required when first_order=true (not applicable here)
3. Pack required items: c, e, x
4. Seal the box when exactly one unit of each required item is included

## Cautions
- Do not assume item inclusion based solely on attribute names
- Strictly follow the fixed packing policy's conditional rules
- First_order=false may exclude certain items but requires explicit policy confirmation
- Verify each item's conditional requirements independently

Current observations and environment feedback always override this skill.