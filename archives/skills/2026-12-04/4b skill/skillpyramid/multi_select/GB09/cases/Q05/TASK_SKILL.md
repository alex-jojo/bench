# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, gift_wrap, member) and seal the box when complete.

## Possible Strategies
1. Evaluate each shelf item against the order's attributes to determine required items
2. Pack items required by at most two attributes
3. Seal the box only when it contains exactly one unit of each required item and no others

## Retrieved Lessons
- Birthday (true) requires c (Birthday card)
- Gift wrap (true) requires e (Decorative ribbon), x (Brand sticker), y (Coaster)
- Member (true) requires a (Tea), b (Cookies), d (Tasting sample), x (Brand sticker)
- Courier (false) does not add additional requirements

## Execution Checklist
1. Pack a (Tea) - required by member
2. Pack b (Cookies) - required by member
3. Pack d (Tasting sample) - required by member
4. Pack c (Birthday card) - required by birthday
5. Pack e (Decorative ribbon) - required by gift wrap
6. Pack x (Brand sticker) - required by both member and gift wrap
7. Pack y (Coaster) - required by gift wrap
8. Seal the box after confirming exactly one unit of each required item is present

## Cautions
- Only pack items required by at most two attributes
- Ensure no extra items are included
- Verify that all required items are packed based on attribute combinations
- Current observations and environment feedback always override this skill