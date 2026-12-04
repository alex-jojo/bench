# Gift Box Packing Policy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes for orders with birthday and first_order attributes using conditional item inclusion rules.

## Possible Strategies
Evaluate order attributes (birthday, first_order) to determine required items using conditional logic. Pack one unit of each required item and seal the box.

## Retrieved Lessons
- multi-select-gb06-r16: Birthday attribute requires item c (Birthday card). First_order attribute requires items a (Tea) and b (Cookies).
- multi-select-gb06-r19: Ensure exactly one unit of each required item is packed. Exclude items not specified by conditional rules (d, f, x, y).
- multi-select-gb06-r08: First_order triggers inclusion of a (Tea) and b (Cookies). Birthday triggers inclusion of c (Birthday card).

## Execution Checklist
1. Confirm order attributes: birthday=true, first_order=true, gift_wrap=false, courier=false
2. Apply conditional rules:
   - Include item a (Tea) for first_order
   - Include item b (Cookies) for first_order
   - Include item c (Birthday card) for birthday
3. Pack each required item using `pack(item)` calls
4. Verify box contains only a, b, c with exactly one unit each
5. Call `seal()` when all required items are included and no extraneous items are present

## Cautions
- Do not include items d (Tasting sample), e (Decorative ribbon), f (Extra cushioning pad), x (Brand sticker), or y (Coaster) as they are not required by current attributes
- Ensure sealing occurs only after all required items are packed
- Verify no duplicate items are added (each required item must be packed exactly once)

Current observations and environment feedback always override this skill.