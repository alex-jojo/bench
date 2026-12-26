# Conditional Gift Box Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Gift Box Packing with Conditional Item Inclusion based on profile attributes (birthday, member, first_order)

## Possible Strategies
1. Evaluate each shelf item against profile attributes (birthday, member, first_order) to determine inclusion
2. Pack one unit of each required item
3. Seal the box when all required items are packed

## Retrieved Lessons
- **multi-select-gb03-r13**: Birthday card (c) is required when birthday is true. Cookies (b) and Tea (a) are conditionally included based on first_order and member status. Tasting sample (d) is included when first_order is true.
- **multi-select-gb03-r17**: Base items Tea (a) and Cookies (b) are always packed. Extra cushioning pad (f) is included when courier is true.
- **multi-select-gb03-r12**: Tasting sample (d) is included when gift_wrap and first_order are both true.

## Execution Checklist
1. **Check profile attributes**: Confirm birthday=true, member=true, first_order=true, gift_wrap=false, courier=false
2. **Determine required items**:
   - **c (Birthday card)**: Required when birthday=true (1 attribute dependency)
   - **a (Tea)**: Required when member=true (1 attribute dependency)
   - **b (Cookies)**: Required when first_order=true (1 attribute dependency)
   - **d (Tasting sample)**: Required when first_order=true (1 attribute dependency)
   - **e (Decorative ribbon)**: Only required when gift_wrap=true (not applicable here)
   - **f (Extra cushioning pad)**: Only required when courier=true (not applicable here)
   - Exclude x (Brand sticker), y (Coaster)
3. **Pack items**:
   - Call `pack("c")` for Birthday card
   - Call `pack("a")` for Tea
   - Call `pack("b")` for Cookies
   - Call `pack("d")` for Tasting sample
4. **Seal the box**:
   - Call `seal()` only when exactly 4 items (c, a, b, d) are present with no duplicates or extras

## Cautions
- Must strictly adhere to the fixed packing policy (max 2 attribute dependencies per item)
- Avoid adding items not explicitly required by profile attributes (e.g., e, f, x, y)
- Verify that gift_wrap and courier status do not affect this profile's requirements
- Do not assume shelf availability of required items (though context implies availability)

Current observations and environment feedback always override this skill.