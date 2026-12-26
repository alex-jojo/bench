# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box according to conditional item inclusion rules derived from order attributes (birthday, first_order), ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Evaluate order attributes using the conditional-item-inclusion policy
2. Pack each item identified by the policy
3. Seal the box only when all required items are included with no extras

## Retrieved Lessons
- **conditional-item-inclusion**: Evaluates item inclusion based on order attributes. For this order, birthday=true requires item c (Birthday card), first_order=true requires items a (Tea) and b (Cookies).
- **multi-select-gb10-r13**: Implements conditional item inclusion for gift box packing. Confirms that only items a, b, and c should be included based on current attributes.
- **multi-select-gb10-r14**: Applies conditional logic for item selection. Reinforces that items d, e, f, x, y are excluded unless explicitly required by other attributes (not applicable here).

## Execution Checklist
1. Verify order attributes: birthday=true, first_order=true, courier=false, gift_wrap=false
2. Pack item a (Tea) exactly once
3. Pack item b (Cookies) exactly once
4. Pack item c (Birthday card) exactly once
5. Ensure no other items (d, e, f, x, y) are included
6. Call seal() only when the box contains [a, b, c] with no duplicates or omissions

## Cautions
- Do not include items not explicitly required by the conditional-item-inclusion policy
- Do not assume additional requirements beyond the tested conditions (e.g., no extra items for "birthday" beyond item c)
- Avoid including items like d, e, f, x, or y unless explicitly required by other attributes (not applicable here)

Current observations and environment feedback always override this skill.