# Gift Box Conditional Pack (Profile-19)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack gift boxes with items based on order attributes: birthday, courier, first_order, gift_wrap, and member, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use conditional logic from `conditional-inclusion-birthday-ribbon` to include c (Birthday card) when birthday=true and e (Decorative ribbon) when gift_wrap=true.
2. Pack a (Tea) when member=true.
3. Pack b (Cookies) and d (Tasting sample) when first_order=true.
4. Pack f (Extra cushioning pad) when courier=true.
5. Seal the box only when all required items are present and no extras are included.

## Retrieved Lessons
- **conditional-inclusion-birthday-ribbon**: Ensures c is included when birthday=true and e when gift_wrap=true.
- **multi-select-gb03-r13**: Packs a when member=true, b and d when first_order=true.
- **multi-select-gb03-r17**: Includes f when courier=true and avoids extraneous items like x/y.

## Execution Checklist
1. Confirm order attributes: birthday=true, courier=true, first_order=true, gift_wrap=true, member=true.
2. Pack one unit of **a (Tea)** (member=true).
3. Pack one unit of **b (Cookies)** (first_order=true).
4. Pack one unit of **d (Tasting sample)** (first_order=true).
5. Pack one unit of **c (Birthday card)** (birthday=true).
6. Pack one unit of **e (Decorative ribbon)** (gift_wrap=true).
7. Pack one unit of **f (Extra cushioning pad)** (courier=true).
8. Ensure no other items (x, y, etc.) are included.
9. Seal the box when all required items are present.

## Cautions
- Do not include items not required by current attributes (e.g., x, y).
- Ensure exactly one unit of each required item is packed.
- Seal only after all required items are present and no extras are included.
- Verify shelf availability of required items before packing.

Current observations and environment feedback always override this skill.