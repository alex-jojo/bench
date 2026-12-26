# Gift Box Packing with Attribute-Based Checks

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by order attributes (courier, gift_wrap, member) and seal it according to strict validation rules.

## Possible Strategies
Evaluate each shelf item against order attributes to determine inclusion, pack exactly one unit of each required item, then seal the box.

## Retrieved Lessons
- **multi-select-gb12-r09**: Attribute-based inclusion checks for courier/gift wrap/member profiles show that `f` (Extra cushioning pad) is required when `courier=true`, and `e` (Decorative ribbon) is required when `gift_wrap=true`.
- **attribute-based-item-inclusion-checks-and-sealing**: Strict validation rules confirm that items like `c` (Birthday card) are excluded when `birthday=false`, and `a`/`b` (Tea/Cookies) are excluded when `first_order=false`.
- **multi-select-gb12-r05**: Handling of gift wrap and member status confirms no additional items are required beyond `e` and `f` for this profile.

## Execution Checklist
1. Confirm order attributes: `courier=true`, `gift_wrap=true`, `member=true`, `birthday=false`, `first_order=false`
2. Pack one unit of `e` (Decorative ribbon) because `gift_wrap=true`
3. Pack one unit of `f` (Extra cushioning pad) because `courier=true`
4. Ensure no other items are packed (e.g., `a`, `b`, `c`, `d`, `x`, `y` are excluded based on attribute checks)
5. Call `seal()` only when exactly two items (`e` and `f`) are present in the box

## Cautions
- Do not assume item requirements based on item names alone (e.g., "ribbon" does not automatically imply inclusion)
- Verify all attribute checks are applied per the fixed store policy (e.g., `first_order=false` excludes `a`/`b`)
- Seal only when exact required items are present (no extras, no missing items)
- Ensure no duplicate items are packed (only one unit per required item)

Current observations and environment feedback always override this skill.