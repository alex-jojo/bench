# Gift-Box Packing Policy Creator

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a gift box according to a fixed packing policy that evaluates shelf items against order attributes (birthday, member, etc.)

## Possible Strategies
1. Evaluate each shelf item against up to two of the five order attributes using patterns from retrieved skills
2. Prioritize items explicitly linked to true attributes (e.g., birthday card for birthday=true)
3. Use reusable logic for courier cushioning when courier is true
4. Avoid assuming item requirements based solely on attribute names

## Retrieved Lessons
- **multi-select-gb08-r19**: Include items a (Tea), b (Cookies), and d (Tasting sample) when member is true. Exclude c (Birthday card) when birthday is false.
- **multi-select-gb08-r09**: Include c (Birthday card) when birthday is true. Exclude d (Tasting sample) when gift_wrap is true.
- **multi-select-gb08-r20**: Include a (Tea) and b (Cookies) when first_order and member are both true.

## Execution Checklist
1. Pack item **a (Tea)** if member is true (observed in r19 and r20)
2. Pack item **b (Cookies)** if member is true (observed in r19 and r20)
3. Pack item **c (Birthday card)** if birthday is true (observed in r09)
4. Pack item **d (Tasting sample)** if member is true (observed in r19)
5. Exclude all other items (e, f, x, y) based on current evidence
6. Seal the box only when exactly one unit of each required item (a, b, c, d) is present

## Cautions
- Do not assume item requirements based solely on attribute names (e.g., "birthday" does not automatically require the birthday card)
- Courier-related items (f) are only needed when courier is true
- First_order status may affect item selection but is false in this case
- Some items (e, x, y) may have untested conditions but are not required under current attributes

Current observations and environment feedback always override this skill.