# Conditional Gift Box Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Packs exactly one unit of each required shelf item based on order attributes (birthday, member, courier) and seals the box.

## Possible Strategies
1. Evaluate order attributes: birthday=true, member=true, courier=true, gift_wrap=false, first_order=false
2. Apply profile-specific rules from retrieved skills:
   - **c (Birthday card)**: Required when birthday=true ✅
   - **e (Decorative ribbon)**: Required when courier=true ✅
   - **d (Tasting sample)**: Required when member=true ✅
   - **a (Tea)**: Required when courier=true (or first_order=true) ✅
3. Exclude items not tied to active attributes (e.g., b, f, y)
4. Pack exactly one unit of each required item
5. Reserve final call for seal()

## Retrieved Lessons
- **conditional-item-packing-based-on-order-attributes**: Use attribute-based inclusion logic
- **multi-select-gb05-r02**: Follow profile-specific item selection rules
- **multi-select-gb05-r13**: Ensure exact item requirements before sealing

## Execution Checklist
1. Confirm birthday=true → pack **c**
2. Confirm courier=true → pack **e**
3. Confirm member=true → pack **d**
4. Confirm courier=true → pack **a**
5. Verify no other items are packed
6. Call seal() when box contains exactly [a, c, d, e]

## Cautions
- Do not include items not explicitly tied to active attributes
- Reserve one call for sealing
- Verify final box contains only required items
Current observations and environment feedback always override this skill.