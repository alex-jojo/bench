# Gift Packing for Birthday First Order with Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a birthday first-order with gift wrap, based on order attributes and fixed packing policy.

## Possible Strategies
1. Identify required items based on birthday, first_order, and gift_wrap attributes.
2. Pack one unit of each required item.
3. Seal the box when all required items are packed.

## Retrieved Lessons
- **multi-select-gb10-r10**: Gift Packing for First Order with Gift Wrap (requires a, b, f for first_order and gift_wrap)
- **multi-select-gb10-r18**: Gift Box Packing Policy for Order Attributes (requires b, d, e, f for first_order and gift_wrap)
- **multi-select-gb10-r03**: Gift Packing Policy for Birthday and Gift Wrap (requires a, b, c, f for birthday and gift_wrap)

## Execution Checklist
1. **Pack** item `a` (Tea) if `first_order` and `gift_wrap` are true.
2. **Pack** item `b` (Cookies) if `gift_wrap` is true.
3. **Pack** item `c` (Birthday card) if `birthday` is true.
4. **Pack** item `d` (Tasting sample) if `first_order` is true.
5. **Pack** item `e` (Decorative ribbon) if `gift_wrap` is true.
6. **Pack** item `f` (Extra cushioning pad) if `gift_wrap` is true.
7. **Seal** the box only after confirming it contains exactly one unit of each required item and no others.

## Cautions
- Ensure items are required based on up to two attributes.
- Avoid extra items or incorrect counts.
- Current observations and environment feedback always override this skill.