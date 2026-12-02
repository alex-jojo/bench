# Gift Box Packing Conditional Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes, pack exactly one unit of each required item, and seal the box when complete.

## Possible Strategies
1. Evaluate order attributes to identify required items using conditional rules.
2. Pack one unit of each required item using `pack(item)`.
3. Seal the box with `seal()` only when it contains exactly the required items.

## Retrieved Lessons
- **Item c (Birthday card)**: Required if `birthday` is true (not applicable here).
- **Item b (Cookies)**: Required if `first_order` is true (not applicable here).
- **Item a (Tea)**: Required if `member` or `first_order` is true (not applicable here).
- **Item f (Extra cushioning pad)**: Required if `courier` is true (not applicable here).
- **Items d, e, x, y**: Never required in this profile (all attributes false).

## Execution Checklist
1. **Check order attributes**: All flags (`birthday`, `member`, `first_order`, `gift_wrap`, `courier`) are false.
2. **Determine required items**: No items are required since none of the attributes are true.
3. **Pack items**: No items need to be packed.
4. **Seal the box**: Call `seal()` when the box is empty (no required items).

## Cautions
- Assumes no default items are required when all attributes are false.
- No items will be packed, so sealing must be done immediately.
- Ensure no unintended items are added to the box.

Current observations and environment feedback always override this skill.