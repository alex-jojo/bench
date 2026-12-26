# Gift Box Policy (Conditional Items)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack items based on order attributes (birthday, gift_wrap, courier) and avoid extraneous items, sealing the box with exactly one unit of each required item.

## Possible Strategies
1. Use conditional rules to determine required items based on order attributes.
2. Pack each required item exactly once.
3. Seal the box only when all required items are included and no extraneous items are present.

## Retrieved Lessons
- **conditional-item-pack**: Packs item c (Birthday card) if birthday is true, item e (Decorative ribbon) if gift_wrap is true, and item f (Extra cushioning pad) if courier is true.
- **multi-select-gb07-r02**: Confirms that items a (Tea), b (Cookies), and d (Tasting sample) are packed as observed when no attribute-based rules apply.

## Execution Checklist
- Check if `gift_wrap` is true. If yes, pack item e (Decorative ribbon).
- Ensure no other items (c, f) are packed since their conditions (birthday, courier) are false.
- Avoid packing items x (Brand sticker), y (Coaster), or any other items not explicitly required by the order attributes.
- Seal the box when exactly one unit of item e is included and no other items are present.

## Cautions
- Do not assume item requirements from attribute names; strictly follow defined conditional rules.
- Verify no extra items are packed, even if they seem related to the order (e.g., item y is explicitly excluded).
- Only one unit of each required item is allowed. Extra copies invalidate the box.

Current observations and environment feedback always override this skill.