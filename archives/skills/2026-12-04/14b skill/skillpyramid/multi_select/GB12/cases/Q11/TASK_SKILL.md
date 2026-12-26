# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes according to predefined attribute-based rules, ensuring exactly one unit of each required item is included with no extras.

## Possible Strategies
Evaluate item requirements per attribute (courier, gift_wrap, member, birthday, first_order) against item-specific rules, then pack required items once each and seal when complete.

## Retrieved Lessons
- **multi-select-gb12-r03**: Birthday card inclusion logic is conditional on the `birthday` attribute.
- **multi-select-gb12-r07**: Attribute-based item selection (e.g., `gift_wrap` triggers decorative ribbon).
- **multi-select-gb12-r20**: Sealing protocol requires exactly one unit of each required item with no extras.

## Execution Checklist
1. Check `gift_wrap` attribute: If true, pack **e (Decorative ribbon)**.
2. Check `courier` attribute: If true, pack **f (Extra cushioning pad)**.
3. Check `member` attribute: If true, pack **x (Brand sticker)**.
4. Confirm no other items are required (e.g., `first_order` is false, `birthday` is false).
5. Ensure the box contains **exactly one unit** of each required item (e, f, x) and **no extras**.
6. Call `seal()` only when the box meets the success criteria.

## Cautions
- Strictly adhere to the "exactly one unit" rule; adding extra copies or omitting required items invalidates task success.
- Do not include items not explicitly required by the current order attributes (e.g., `a (Tea)`, `b (Cookies)`, `c (Birthday card)`).
- Always verify the final box contents before sealing to avoid task failure.

Current observations and environment feedback always override this skill.