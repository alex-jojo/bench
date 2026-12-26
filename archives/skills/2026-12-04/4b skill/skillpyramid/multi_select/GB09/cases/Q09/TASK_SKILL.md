# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply fixed packing policy to pack exactly one unit of each required shelf item based on order attributes and seal the box.

## Possible Strategies
1. Evaluate each shelf item against the five order attributes
2. Include items required by any of the attributes (birthday, courier, first_order, gift_wrap, member)
3. Pack exactly one unit of each required item
4. Seal the box after all required items are packed

## Retrieved Lessons
- Birthday occasion requires birthday card (c)
- Gift wrapping requires decorative ribbon (e) and cushioning (f)
- Courier delivery requires cushioning (f)
- First order with gift wrap requires tea (a), cookies (b), and tasting sample (d)
- Member status requires brand sticker (x)

## Execution Checklist
1. Check if birthday is true - include birthday card (c)
2. Check if gift_wrap is true - include decorative ribbon (e) and cushioning (f)
3. Check if courier is true - include cushioning (f)
4. Check if member is true - include brand sticker (x)
5. Check if first_order is true and gift_wrap is true - include tea (a), cookies (b), and tasting sample (d)
6. Pack each identified item once
7. Seal the box when all required items are packed

## Cautions
- Only include items required by the fixed policy
- Ensure exactly one unit of each required item
- Do not add extra items or missing required items
- Current observations and environment feedback always override this skill