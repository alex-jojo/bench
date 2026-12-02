# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply conditional item inclusion logic for gift boxes based on order attributes, ensuring exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. Identify required items based on `gift_wrap`, `courier`, and `first_order` attributes
2. Pack one unit of each required item
3. Verify no unneeded items are included
4. Seal the box with exactly the required items

## Retrieved Lessons
- **multi-select-gb11-r12**: Add `a` (Tea) for `first_order` in addition to base rules
- **conditional-item-inclusion**: 
  - `gift_wrap` requires `e` (Decorative ribbon) and `x` (Brand sticker)
  - `courier` requires `f` (Extra cushioning pad)
  - `first_order` requires `b` (Cookies) and `d` (Tasting sample)
- **multi-select-gb11-r10**: Exclude `x` (Brand sticker) and `y` (Coaster) when not specified

## Execution Checklist
- Confirm `gift_wrap` is true → pack `e` and `x`
- Confirm `courier` is true → pack `f`
- Confirm `first_order` is true → pack `a`, `b`, and `d`
- Verify no other items (like `y` Coaster) are included
- Reserve final call to seal() when box contains exactly: `a`, `b`, `d`, `e`, `f`, `x`

## Cautions
- Do not add items not specified in the packing policy
- Ensure no duplicates beyond required quantities
- Verify attribute combinations before item selection
- Reserve final seal call for last step
- Avoid including `y` (Coaster) which is never required

Current observations and environment feedback always override this skill.