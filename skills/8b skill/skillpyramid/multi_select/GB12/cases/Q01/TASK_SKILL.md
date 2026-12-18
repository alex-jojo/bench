# Gift Box Packing Decision

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine which items to include in a gift box based on order attributes and fixed policies, then pack and seal the box with exactly one unit of each required item.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier)
2. Apply fixed packing rules to identify required items
3. Pack one unit of each required item
4. Seal the box when it contains exactly the required items

## Retrieved Lessons
- Always include `f` (Extra cushioning pad) if courier is true
- Include `x` (Brand sticker) if member or first_order is true
- Include `y` (Coaster) if member or first_order is true
- Include `a` (Tea) if member is true, first_order is true, or first_order is false
- Include `b` (Cookies) if first_order is true, member is true, or first_order is false
- Include `c` (Birthday card) if birthday is true
- Include `d` (Tasting sample) if gift_wrap is true or first_order is true
- Include `e` (Decorative ribbon) if gift_wrap is true or first_order is true
- Avoid `e` when gift_wrap is false
- Avoid `x` when gift_wrap is false
- Avoid `y` when gift_wrap is false

## Execution Checklist
1. Verify current order attributes: birthday=false, member=false, first_order=false, gift_wrap=false, courier=false
2. Pack exactly one unit of each required item based on policy:
   - `a` (Tea) - Condition met (first_order is false)
   - `b` (Cookies) - Condition met (first_order is false)
3. Confirm no other items are packed
4. Call seal() when box contains exactly the required items

## Cautions
- Policy may require items even without active flags
- Ensure no extra or missing items in the box
- Verify all conditions against current order attributes
- Avoid adding items not specified in the policy

Current observations and environment feedback always override this skill.