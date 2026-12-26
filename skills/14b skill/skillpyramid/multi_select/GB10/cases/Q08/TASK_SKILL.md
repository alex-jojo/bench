# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes, using a reusable policy for item selection.

## Possible Strategies
Evaluate order attributes using the conditional-item-inclusion policy to determine required items, then pack each required item once and seal the box.

## Retrieved Lessons
- **conditional-item-inclusion**: Determines item inclusion based on order attributes. For this order (courier: true, member: true), the rule "Check if `courier` is true → include item `f` (Extra cushioning pad)" applies.
- **multi-select-gb10-r13**: Implements gift box packing policy with conditional item inclusion. Only item `f` is required based on the current attributes.
- **multi-select-gb10-r14**: Confirms that no other attributes (birthday: false, gift_wrap: false, first_order: false) trigger additional items.

## Execution Checklist
1. Use the `conditional-item-inclusion` policy to determine required items:
   - `courier` is true → include item `f` (Extra cushioning pad)
   - No other attributes (birthday, gift_wrap, first_order) are true → no additional items
2. Pack exactly one unit of item `f` using `pack("f")`
3. Seal the box using `seal()` when the box contains only item `f` and no other items

## Cautions
- Do not include items not explicitly required by the conditional-item-inclusion policy (e.g., `c`, `e`, `a`, `b`)
- Member status (true) is not linked to any item inclusion rules in the provided context
- Avoid assumptions about item requirements based on item names or member status alone

Current observations and environment feedback always override this skill.