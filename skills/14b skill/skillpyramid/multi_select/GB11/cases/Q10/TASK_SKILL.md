# Gift Box Packing Policy Implementation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Implement the store's fixed packing policy for gift boxes using order attributes (birthday, member, courier) to determine required items.

## Possible Strategies
1. Evaluate each shelf item against the packing policy using order attributes
2. Include items required by up to two attributes (birthday, member, courier)
3. Pack exactly one unit of each required item
4. Seal the box when all required items are included

## Retrieved Lessons
- Standard non-birthday orders require items `a` (Tea), `b` (Cookies), and `d` (Tasting sample) when at least one of `first_order`, `member`, or `courier` is true
- Courier delivery (`courier: true`) requires `f` (Extra cushioning pad)
- Birthday orders (`birthday: true`) require `c` (Birthday card)
- Avoid unneeded items like `x` (Brand sticker) even with `member: true`

## Execution Checklist
1. Check order attributes: `birthday: true`, `member: true`, `courier: true`
2. Include required items based on attributes:
   - `c` (Birthday card) for `birthday: true`
   - `f` (Extra cushioning pad) for `courier: true`
   - `a` (Tea), `b` (Cookies), `d` (Tasting sample) for `member: true` or `courier: true`
3. Pack each required item exactly once using `pack(item)`
4. Seal the box with `seal()` when all required items are included

## Cautions
- Strictly follow the fixed packing policy which may require items based on combinations of attributes
- Courier delivery may require specific items like cushioning pads
- Birthday status requires inclusion of birthday card (c)
- Avoid including unneeded items like `x` (Brand sticker) or `y` (Coaster)

Current observations and environment feedback always override this skill.