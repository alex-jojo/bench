# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item inclusion for gift boxes based on order attributes (member, birthday, first_order, gift_wrap, courier)

## Possible Strategies
Evaluate each shelf item against the order's attributes using a predefined policy that links items to up to two attributes. Pack each required item once, then seal.

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Establishes that:
  - `member=true` → Tea (a), Cookies (b), Tasting sample (d)
  - `birthday=true` → Birthday card (c)
  - `gift_wrap=true` → Decorative ribbon (e)
  - `courier=true` → Extra cushioning pad (f)
- **multi-select-gb07-r04**: Confirmed inclusion of a, b, d under `member=true`
- **multi-select-gb07-r20**: Confirmed inclusion of e (gift_wrap), f (courier), and a/b with member/first_order

## Execution Checklist
1. Confirm current order attributes: `birthday=true`, `member=true`, `first_order=true`, `gift_wrap=true`, `courier=true`
2. Pack items based on attribute triggers:
   - Pack `a` (Tea) for `member=true`
   - Pack `b` (Cookies) for `member=true`
   - Pack `c` (Birthday card) for `birthday=true`
   - Pack `d` (Tasting sample) for `member=true`
   - Pack `e` (Decorative ribbon) for `gift_wrap=true`
   - Pack `f` (Extra cushioning pad) for `courier=true`
3. Ensure no items are packed that are not triggered by any attribute
4. Seal the box after exactly one unit of each required item is added

## Cautions
- Do not assume items are required unless explicitly tied to an attribute
- Verify attribute-to-item mappings with environment feedback
- Avoid including items like `x` (Brand sticker) or `y` (Coaster) unless triggered by attributes
- Single trajectory evidence may not confirm universal rules

Current observations and environment feedback always override this skill.