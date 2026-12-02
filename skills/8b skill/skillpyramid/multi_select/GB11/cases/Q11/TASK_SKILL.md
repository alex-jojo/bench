# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for gift wrapping when `gift_wrap`, `member`, and `courier` attributes are true, ensuring exactly one unit of each required item is packed before sealing.

## Possible Strategies
1. Pack items based on attribute combinations:
   - `gift_wrap` true → pack `e` (Decorative ribbon) and `x` (Brand sticker)
   - `courier` true → pack `f` (Extra cushioning pad)
   - `member` true → pack `b` (Cookies) and `a` (Tea)
2. Verify no unneeded items like `y` (Coaster) are included
3. Seal only after confirming exact item counts

## Retrieved Lessons
- From `conditional-item-inclusion`: Use attribute-specific rules for item inclusion
- From `multi-select-gb11-r12`: Add `a` (Tea) for `member` and `courier` combinations
- From `multi-select-gb11-r10`: Exclude `x` and `y` only when specific conditions are met

## Execution Checklist
- Pack `a` (Tea) for `member` true
- Pack `b` (Cookies) for `member` true
- Pack `e` (Decorative ribbon) for `gift_wrap` true
- Pack `f` (Extra cushioning pad) for `courier` true
- Pack `x` (Brand sticker) for `gift_wrap` true
- Confirm box contains only these items
- Call `seal()` when ready

## Cautions
- Assumes no conflicting rules between attributes
- Does not include `y` (Coaster) which is never required
- Requires accurate interpretation of order attributes
- Final verification is critical to avoid extra units

Current observations and environment feedback always override this skill.