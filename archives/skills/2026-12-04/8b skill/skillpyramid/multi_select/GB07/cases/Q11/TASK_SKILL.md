# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box when all conditions are met.

## Possible Strategies
1. Analyze order attributes (birthday, member, first_order, gift_wrap, courier)
2. Identify required shelf items based on attribute combinations:
   - Required items: a (Tea), b (Cookies), e (Decorative ribbon), f (Extra cushioning pad)
   - Excluded items: c (Birthday card), d (Tasting sample), x (Brand sticker), y (Coaster)
3. Pack exactly one unit of each required item
4. Seal the box with no extraneous items

## Retrieved Lessons
- **Item e (Decorative ribbon)**: Required when `gift_wrap` is true (confirmed by R13 and R07)
- **Item f (Extra cushioning pad)**: Required when `courier` is true (confirmed by R18 and R20)
- **Item a (Tea)**: Required when `member` is true (confirmed by R18 and R20)
- **Item b (Cookies)**: Required when `member` is true (confirmed by R18 and R20)
- **Item c (Birthday card)**: Only required when `birthday` is true (excluded here as `birthday` is false)

## Execution Checklist
1. Verify order attributes: `member` = true, `gift_wrap` = true, `courier` = true
2. Pack item a (Tea) - required for member status
3. Pack item b (Cookies) - required for member status
4. Pack item e (Decorative ribbon) - required for gift wrapping
5. Pack item f (Extra cushioning pad) - required for courier delivery
6. Confirm box contains exactly [a, b, e, f] with no extras
7. Call `seal()` when all required items are included and no others are present

## Cautions
- Do not include items not explicitly required by conditions (c, d, x, y)
- Reserve final seal call to validate exact item counts
- Use only the required items: a, b, e, f
- Ensure no duplicate packs or missing items in the final box

Current observations and environment feedback always override this skill.