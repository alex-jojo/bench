# Gift Box Conditional Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes (birthday, first_order, courier, gift_wrap) using a reusable policy for item selection.

## Possible Strategies
1. Use conditional logic to determine required items based on order attributes
2. Pack exactly one unit of each required item
3. Seal the box only when all required items are included and no extras are present

## Retrieved Lessons
- conditional-item-inclusion: Evaluates order attributes to determine required items (birthday → c, first_order → a+b, courier → f, gift_wrap → e)
- multi-select-gb10-r13: Implements packing workflow using conditional-item-inclusion output followed by sealing
- multi-select-gb10-r14: Enforces strict adherence to conditional-item-inclusion results, avoiding assumptions about item necessity

## Execution Checklist
1. Check order attributes: birthday=true, first_order=true, courier=false, gift_wrap=false
2. Apply conditional rules:
   - Include item c (Birthday card) for birthday=true
   - Include items a (Tea) and b (Cookies) for first_order=true
   - Exclude items e (Decorative ribbon) and f (Extra cushioning pad) since gift_wrap=false and courier=false
3. Pack items a, b, and c (each exactly once)
4. Verify box contains only [a, b, c] with no duplicates or omissions
5. Call seal() when all required items are packed

## Cautions
- Do not include items not explicitly required by the conditional rules (d, e, f, x, y)
- Member status is true but not associated with any item inclusion rules in current policy
- Avoid assumptions about item necessity based on item names (e.g., "Birthday card" only included when birthday=true)
- Courier and gift_wrap attributes are false in this case, so their associated items are excluded

Current observations and environment feedback always override this skill.