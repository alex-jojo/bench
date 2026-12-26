# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items using conditional rules based on order attributes and pack exactly one unit of each required item before sealing.

## Possible Strategies
1. Evaluate each shelf item against order attributes using conditional rules.
2. Pack items that meet their specific conditionals (e.g., gift_wrap for ribbons, first_order for tasting samples).
3. Seal the box only when it contains exactly the required items and no extras.

## Retrieved Lessons
- **conditional-item-inclusion-based-on-attributes**: Items are included based on order attributes:
  - `c` (Birthday card) requires `birthday: true`
  - `f` (Extra cushioning pad) requires `courier: true`
  - `a`/`b` (Tea/Cookies) require `first_order: true` or `member: true`
  - `d`/`e` (Tasting sample/Ribbon) require `gift_wrap: true`
  - `y` (Coaster) requires `courier: true`
- **multi-select-gb04-r09**: First-order customers require a tasting sample (`d`), but this is irrelevant when `first_order: false`.
- **multi-select-gb04-r10**: Items like `x` (Brand sticker) have ambiguous rules but are not required when `member` and `first_order` are false.

## Execution Checklist
1. **Verify order attributes**: Confirm `birthday`, `member`, `first_order`, `gift_wrap`, and `courier` are all `false` (no active flags).
2. **Evaluate item conditions**:
   - `c` (Birthday card): Skip (requires `birthday: true`)
   - `f` (Extra cushioning pad): Skip (requires `courier: true`)
   - `a`/`b` (Tea/Cookies): Skip (requires `first_order: true` or `member: true`)
   - `d` (Tasting sample): Skip (requires `gift_wrap: true`)
   - `e` (Decorative ribbon): Skip (requires `gift_wrap: true`)
   - `y` (Coaster): Skip (requires `courier: true`)
   - `x` (Brand sticker): No clear rule applies (ambiguous in retrieved skills)
3. **Pack required items**: None required under current conditions.
4. **Seal the box**: Call `seal()` when the box contains exactly the required items (none in this case) and no extras.

## Cautions
- **No active flags**: All items are excluded by default unless their specific conditions are met.
- **Ambiguous rules**: Items like `x` (Brand sticker) lack clear inclusion rules and should be avoided unless explicitly required.
- **Sealing condition**: Ensure the box is empty before sealing to avoid incorrect inclusion of unneeded items.

Current observations and environment feedback always override this skill.