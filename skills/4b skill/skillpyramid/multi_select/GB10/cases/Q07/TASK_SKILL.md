# Gift Packing Based on Profile

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on customer profile attributes (birthday, first_order, gift_wrap, courier, member) and seal the box.

## Possible Strategies
1. Identify required items using attribute conditions:
   - Always required: a (Tea), b (Cookies)
   - Conditional requirements:
     - c (Birthday card) if birthday is true
     - e (Decorative ribbon) and f (Extra cushioning pad) if gift_wrap is true
     - d (Tasting sample) if courier is true
     - x (Brand sticker) if member is true
     - y (Coaster) if first_order is true
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Framework for attribute-based item selection.
- **gift-packing-by-attributes**: Method for evaluating item requirements against attributes.

## Execution Checklist
1. Check order attributes: birthday=true, first_order=true, gift_wrap=true, courier=false, member=false.
2. Pack a (Tea) and b (Cookies) as always required.
3. Pack c (Birthday card) due to birthday=true.
4. Pack e (Decorative ribbon) due to gift_wrap=true.
5. Pack y (Coaster) due to first_order=true.
6. Ensure no extra items (d, f, x) are packed.
7. Call seal() only after confirming exactly one unit of each required item (a, b, c, e, y) is present.

## Cautions
- Avoid packing items not explicitly required by attributes (e.g., d, f, x).
- Ensure exactly one unit of each required item.
- Do not exceed 12 tool calls.
- Current observations and environment feedback always override this skill.