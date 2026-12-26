# Gift Box Policy for Conditional Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required gift box items based on order attributes (birthday, first_order, gift_wrap, etc.) and pack them exactly once, then seal the box.

## Possible Strategies
1. Evaluate all order attributes to identify which conditional rules apply
2. Use retrieved skills to determine item inclusion based on attribute states
3. Pack required items exactly once and seal when complete

## Retrieved Lessons
- **multi-select-gb06-r13**: When first_order is true, include a (Tea), b (Cookies), and d (Tasting sample)
- **multi-select-gb06-r15**: When first_order is false, include a (Tea) and b (Cookies) exclusively
- **multi-select-gb06-r16**: Consider courier status for f (Extra cushioning pad) and gift_wrap for e (Decorative ribbon)

## Execution Checklist
1. Confirm all order attributes are false (birthday: false, first_order: false, gift_wrap: false, courier: false)
2. Apply rule from multi-select-gb06-r15: When first_order is false, pack exactly a (Tea) and b (Cookies)
3. Verify no other attributes are true that would trigger additional item requirements
4. Use pack("a") and pack("b") to add required items
5. Call seal() when exactly two items (a and b) are in the box with no extraneous items

## Cautions
- Do not assume item requirements based on item names alone
- Verify all attributes are explicitly false before applying rules
- Avoid packing items without explicit conditional triggers
- Do not include items like c (Birthday card) or e (Decorative ribbon) when their triggering attributes are false

Current observations and environment feedback always override this skill.