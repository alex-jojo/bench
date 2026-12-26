# Gift Box Packing for Courier Birthday Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with items based on order attributes including birthday, courier, first_order, gift_wrap, and member, ensuring exactly one unit of each required item is included.

## Possible Strategies
1. Use the `pack-extra-cushioning-pad-for-courier` skill to include item f when courier is true.
2. Include items a (Tea), b (Cookies), and c (Birthday card) when birthday is true based on historical evidence.
3. Avoid items d (Tasting sample) and others not explicitly required by order attributes.

## Retrieved Lessons
- **pack-extra-cushioning-pad-for-courier**: Requires item f (Extra cushioning pad) when courier delivery is true.
- **multi-select-gb09-r06**: Confirms item c (Birthday card) is required when birthday is true, as its absence caused a task failure.
- **multi-select-gb09-r19**: Indicates items a, b, and c are required when birthday is true, while item d should be excluded.

## Execution Checklist
1. Check if `courier: true` and pack item f using the `pack-extra-cushioning-pad-for-courier` logic.
2. Check if `birthday: true` and pack items a (Tea), b (Cookies), and c (Birthday card).
3. Avoid packing item d (Tasting sample) when `birthday: true`.
4. Do not include items e, x, or y unless explicitly required by order attributes (no evidence for this profile).
5. Seal the box only when it contains exactly one unit of items a, b, c, and f (if applicable).

## Cautions
- Do not assume item inclusion based solely on attribute names; verify against packing policy.
- Avoid adding extra copies of required items.
- Historical evidence shows that including unneeded items (like d, e, x, y) can lead to task failure even if they earn initial rewards.
- The `gift_wrap` attribute is true but does not directly correspond to any required item in this profile based on available evidence.

Current observations and environment feedback always override this skill.