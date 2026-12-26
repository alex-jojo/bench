# Gift Box Conditional Pack

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items conditionally determined by order attributes (birthday, courier, member) and seal the box when all required items are included.

## Possible Strategies
1. Use conditional logic based on the current order's attributes to determine required items.
2. Pack exactly one unit of each required item.
3. Seal the box only when all required items are present and no extraneous items are included.

## Retrieved Lessons
- **conditional-item-inclusion**: Items are included based on specific attributes (birthday → item c, courier → item f, gift_wrap → item e).
- **multi-select-gb03-r20**: Items a, b, d are included if `member` and `first_order` are both true. Not applicable here since `first_order` is false.
- **multi-select-gb03-r09**: Excludes item y (Coaster) in profiles with `member=true` and `first_order=true`. Not applicable here due to `first_order=false`.

## Execution Checklist
1. **Check order attributes**:
   - `birthday=true` → Include item c (Birthday card).
   - `courier=true` → Include item f (Extra cushioning pad).
   - `gift_wrap=false` → Exclude item e (Decorative ribbon).
   - `member=true` and `first_order=false` → Exclude items a, b, d (Tea, Cookies, Tasting sample).
2. **Pack required items**:
   - Call `pack('c')` to include the birthday card.
   - Call `pack('f')` to add extra cushioning for courier delivery.
3. **Seal the box**:
   - Ensure only items c and f are in the box.
   - Call `seal()` when all required items are packed and no unneeded items are present.

## Cautions
- Do not include items not explicitly required by the current order's attributes (e.g., a, b, d, e, y).
- Courier delivery requires item f (padding) but not decorative elements like e.
- Membership status (`member=true`) alone does not trigger inclusion of items unless paired with `first_order=true` (not the case here).

Current observations and environment feedback always override this skill.