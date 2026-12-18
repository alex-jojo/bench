# Gift Box Conditional Packing Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes and pack exactly one unit of each required item into a gift box, then seal it.

## Possible Strategies
1. Analyze order attributes to identify required items
2. Pack one unit of each required item using pack() calls
3. Seal the box with seal() after confirming all required items are included

## Retrieved Lessons
- **conditional-item-inclusion**: Items c (Birthday card), e (Decorative ribbon), and f (Extra cushioning pad) are included when their corresponding attributes (birthday, gift_wrap, courier) are true.
- **multi-select-gb01-r02**: Items a (Tea) and b (Cookies) are required when member is false or first_order is true, and when first_order is true with gift_wrap false respectively.
- **multi-select-gb01-r05**: Item d (Tasting sample) is required when first_order is true.

## Execution Checklist
1. **Check order attributes**:
   - birthday: true → include item c
   - first_order: true → include items a, b, d
   - gift_wrap: false → exclude item e
   - courier: false → exclude item f
2. **Pack required items**:
   - Pack `a` (Tea) - required due to member=false and first_order=true
   - Pack `b` (Cookies) - required due to first_order=true and gift_wrap=false
   - Pack `c` (Birthday card) - required due to birthday=true
   - Pack `d` (Tasting sample) - required due to first_order=true
3. **Verify no extra items**:
   - Ensure items x (Brand sticker) and y (Coaster) are not included
4. **Seal the box**:
   - Call seal() only after confirming all required items are present and no extras exist

## Cautions
- **Attribute conflicts**: Ensure no overlapping conditions from different skills are misinterpreted
- **Unlisted items**: Avoid including items not specified in the required list (a, b, c, d)
- **Attribute changes**: If any attribute values change during execution, re-evaluate required items immediately
- **Sealing timing**: Do not seal until all required items are confirmed in the box

Current observations and environment feedback always override this skill.