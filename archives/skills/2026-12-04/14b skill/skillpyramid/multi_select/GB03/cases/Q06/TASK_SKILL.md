# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item selection for gift boxes based on order attributes (member, gift_wrap, etc.), ensuring exactly one unit of each required item is packed.

## Possible Strategies
1. Parse current order attributes (member: true, gift_wrap: true, others assumed false)
2. Apply conditional inclusion logic from retrieved skills:
   - Include `c` (Birthday card) when `gift_wrap` is true
   - Include `e` (Decorative ribbon) when `gift_wrap` is true
   - Include `a` (Tea) when `member` is true
3. Pack each required item exactly once
4. Seal the box when all required items are present

## Retrieved Lessons
- multi-select-gb03-r13: Conditional inclusion of `c` and `e` based on `birthday` or `gift_wrap` attributes
- multi-select-gb03-r17: Base items `a` and `b` are prioritized, with `f` included if `courier` is true
- multi-select-gb03-r18: Attribute-based evaluation for `first_order` and `courier` impacts

## Execution Checklist
1. Confirm order attributes: `member: true`, `gift_wrap: true`, others false
2. Pack `a` (Tea) because `member` is true
3. Pack `c` (Birthday card) because `gift_wrap` is true
4. Pack `e` (Decorative ribbon) because `gift_wrap` is true
5. Verify no other items are required (exclude `b`, `d`, `f`, `x`, `y` based on current attributes)
6. Seal the box when exactly three items (`a`, `c`, `e`) are present with no extras

## Cautions
- Avoid adding items not required by current attributes (e.g., `b`, `d`, `f`, `x`, `y`)
- Ensure exactly one unit of each required item is packed
- Reserve final call for sealing after all required items are included
- Do not assume attributes not explicitly provided (e.g., `first_order`, `birthday` are false)

Current observations and environment feedback always override this skill.