# Gift Box Condition Checker

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which shelf items should be included in the gift box based on order attributes (courier, gift_wrap) using conditional inclusion rules.

## Possible Strategies
Evaluate shelf items against order attributes using conditional rules derived from retrieved skills. Pack exactly one unit of each item meeting inclusion criteria.

## Retrieved Lessons
- The `conditional-item-inclusion` skill provides core logic for adding items based on order attributes: `c` (Birthday card) if `birthday` is true, `e` (Decorative ribbon) if `gift_wrap` is true, and `f` (Extra cushioning pad) if `courier` is true.
- Multi-select-gb01-r18 confirms that `e` (Decorative ribbon) should be included when `gift_wrap` is true, and `f` (Extra cushioning pad) when `courier` is true.

## Execution Checklist
1. Check if `gift_wrap` is true. If yes, pack one unit of `e` (Decorative ribbon).
2. Check if `courier` is true. If yes, pack one unit of `f` (Extra cushioning pad).
3. Do not pack any other items unless explicitly required by order attributes.
4. Seal the box only when exactly one unit of each required item (`e` and `f`) is present with no extraneous items.

## Cautions
- Do not assume item requirements based solely on item names (e.g., "ribbon" does not automatically mean `e` is required).
- Courier and gift_wrap attributes may interact with multiple items, but only `e` and `f` are required in this profile.
- Strictly follow packing policy even if it contradicts intuitive expectations (e.g., no additional items like `a` or `b` unless explicitly required).

Current observations and environment feedback always override this skill.