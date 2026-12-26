# Attribute-Driven Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on customer order attributes, ensuring no extra or missing items.

## Possible Strategies
1. Evaluate order attributes to determine required items
2. Pack exactly one unit of each required item
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- Items are required based on up to two attributes (birthday, member, first_order, gift_wrap, courier)
- Member status requires brand sticker (x)
- First order requires tea (a), cookies (b), coaster (y)
- Courier delivery requires tasting sample (d) and cushioning pad (f)
- Gift wrap requires decorative ribbon (e)
- Birthday requires birthday card (c)

## Execution Checklist
1. Check if "birthday" is true → include c (Birthday card)
2. Check if "member" is true → include x (Brand sticker)
3. Check if "first_order" is true → include a (Tea), b (Cookies), y (Coaster)
4. Check if "courier" is true → include d (Tasting sample), f (Extra cushioning pad)
5. Check if "gift_wrap" is true → include e (Decorative ribbon)
6. Pack exactly one unit of each required item (a, b, c, d, e, f, x, y)
7. Seal the box only when it contains exactly one unit of each required item and no others

## Cautions
- Avoid adding unneeded items (e.g., x may not be required in some profiles)
- Ensure exactly one unit of each required item
- Sealing is only allowed when the box meets the exact requirements
- Current observations and environment feedback always override this skill