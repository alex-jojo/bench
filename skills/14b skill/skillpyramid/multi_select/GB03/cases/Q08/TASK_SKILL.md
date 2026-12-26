# Gift-Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items determined by conditional logic based on customer profile attributes (courier, member, first_order, birthday, gift_wrap).

## Possible Strategies
Evaluate shelf items against active profile attributes using conditional inclusion rules from retrieved skills. Pack each required item once and seal the box.

## Retrieved Lessons
- **multi-select-gb03-r20**: Items a (Tea), b (Cookies), d (Tasting sample) are conditionally included if `member: true` and `first_order: true`. Not applicable here since `first_order: false`.
- **multi-select-gb03-r09**: Excludes item y (Coaster) in profiles with `member: true`, `first_order: true`, `gift_wrap: true`, `courier: true`. Not applicable here since `first_order: false`.
- **multi-select-gb03-r07**: Item f (Extra cushioning pad) is included if `courier: true`. Item c (Birthday card) is included if `birthday: true`, item e (Decorative ribbon) if `gift_wrap: true`.

## Execution Checklist
1. Confirm current order attributes: `courier: true`, `member: true`, `first_order: false`, `birthday: false`, `gift_wrap: false`.
2. Apply conditional inclusion rules:
   - Item f (Extra cushioning pad) is required because `courier: true`.
   - Items c, e are excluded because `birthday: false` and `gift_wrap: false`.
   - Items a, b, d are excluded because `first_order: false`.
3. Pack item f once using `pack("f")`.
4. Seal the box using `seal()` when exactly one unit of each required item is present and no extraneous items are included.

## Cautions
- Do not assume item requirements based on item names alone (e.g., "Birthday card" is not required when `birthday: false`).
- Avoid over-packing by strictly adhering to conditional rules.
- Ensure the box is sealed only after all required items are packed and no unneeded items are present.

Current observations and environment feedback always override this skill.