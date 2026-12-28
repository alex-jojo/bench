# Gift Box Packing Policy for First Order Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for a first-order member with no gift wrap and non-birthday occasion.

## Possible Strategies
1. Identify required items based on member status and first_order attributes
2. Prioritize brand sticker (x) for members
3. Include cushioning pad (f) for first orders
4. Exclude items related to birthday or gift wrap

## Retrieved Lessons
- Members receive brand sticker (x)
- First orders include cushioning pad (f)
- No items for birthday or gift wrap when attributes are false

## Execution Checklist
- Check member status (true)
- Check first_order status (true)
- Check gift_wrap status (false)
- Check birthday status (false)
- Pack brand sticker (x)
- Pack cushioning pad (f)
- Pack tea (a)
- Pack cookies (b)
- Seal box after exactly one unit of each required item (a, b, x, f)

## Cautions
- Assumes fixed packing policy
- Overrides environment feedback if necessary
- Does not include items for birthday or gift wrap when attributes are false
Current observations and environment feedback always override this skill.