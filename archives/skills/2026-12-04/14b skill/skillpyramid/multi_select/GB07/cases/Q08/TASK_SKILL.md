# Gift Box Packing Conditional Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional item inclusion for gift box packing based on order attributes (member, birthday, first_order, gift_wrap, courier)

## Possible Strategies
Evaluate order attributes against item-specific inclusion rules derived from the packing policy and historical records. Prioritize attribute-driven inclusions while avoiding extraneous items.

## Retrieved Lessons
- **attribute-driven-item-inclusion-schema**: Items are conditionally included based on specific attributes (e.g., gift_wrap → decorative ribbon, courier → cushioning pad).
- **multi-select-gb07-r11**: First_order=true + courier=true → Tea (a), Cookies (b), Extra cushioning pad (f).
- **multi-select-gb07-r20**: gift_wrap=true → Decorative ribbon (e); courier=true → Extra cushioning pad (f).

## Execution Checklist
1. Confirm order attributes: first_order=true, courier=true, gift_wrap=true.
2. Pack **Tea (a)** and **Cookies (b)** due to first_order=true (per r11).
3. Pack **Decorative ribbon (e)** due to gift_wrap=true (per r20).
4. Pack **Extra cushioning pad (f)** due to courier=true (per r11 and r20).
5. Verify box contains exactly [a, b, e, f] with no duplicates or extraneous items.
6. Call seal() when all required items are included.

## Cautions
- Do not include items not explicitly required by active attributes (e.g., Birthday card c, Tasting sample d).
- Ensure exactly one unit of each required item is packed.
- Avoid assumptions about item inclusion beyond attribute-driven rules.

Current observations and environment feedback always override this skill.