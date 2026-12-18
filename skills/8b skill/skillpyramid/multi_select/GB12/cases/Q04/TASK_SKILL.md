# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items to include in a gift box based on order attributes like membership, first-time purchase, gift wrapping, and delivery method.

## Possible Strategies
1. Analyze order attributes (birthday, member, etc.) 
2. Identify required shelf items based on policy 
3. Pack exactly one unit of each required item 
4. Seal the box with no extraneous items

## Retrieved Lessons
- Always include:
  - `x` (Brand sticker) if `member` is true or `first_order` is true
  - `y` (Coaster) if `member` is true or `first_order` is true
  - `c` (Birthday card) if `birthday` is true
  - `a` (Tea) if `member` is true, `first_order` is true, or `first_order` is false
  - `b` (Cookies) if `first_order` is true, `member` is true, or `first_order` is false
- Exclude:
  - `d` (Tasting sample) when `gift_wrap` is false
  - `e` (Decorative ribbon) when `gift_wrap` is false
  - `f` (Extra cushioning pad) when `courier` is false

## Execution Checklist
- Check `birthday` is true → include `c`
- Check `member` is true → include `x` and `y`
- Check `member` is true → include `a` and `b`
- Confirm no other items are included
- Reserve final call for `seal()`

## Cautions
- Do not include `f` when `courier` is false
- Verify quantities against historical records for identical attributes
- Reserve final seal call to ensure correct completion
- Avoid adding extra items beyond the required list

Current observations and environment feedback always override this skill.