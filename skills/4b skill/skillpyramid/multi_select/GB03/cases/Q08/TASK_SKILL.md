# Gift Box Packing for Member with Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a member with courier delivery, based on fixed packing policy and order attributes.

## Possible Strategies
1. **Identify required items** by evaluating shelf items against order attributes (member, courier, first_order, birthday, gift_wrap).
2. **Pack each required item once** using the `pack(item)` tool.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r20**: Member + courier logic requires `b` (Cookies), `d` (Tasting sample), and `f` (Extra cushioning pad) when `first_order` is false.
- **multi-select-gb03-r16**: Courier delivery requires `d` (Tasting sample) and `f` (Extra cushioning pad); member status requires `b` (Cookies).

## Execution Checklist
1. **Check order attributes**: 
   - Member is true, courier is true, first_order is false, birthday is false, gift_wrap is false.
2. **Pack required items**:
   - `b` (Cookies) — required by member status.
   - `d` (Tasting sample) — required by courier delivery.
   - `f` (Extra cushioning pad) — required by courier delivery.
3. **Avoid packing unneeded items**:
   - Do not pack `a` (Tea), `c` (Birthday card), `e` (Decorative ribbon), `x` (Brand sticker), or `y` (Coaster) as they are not required in this profile.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of `b`, `d`, and `f` and no other items.

## Cautions
- **No extra items**: Ensure no additional items are packed beyond the required ones.
- **Attribute verification**: Double-check order attributes before packing to avoid errors.
- **Sealing timing**: Reserve the final call for sealing only after all required items are confirmed to be packed once.