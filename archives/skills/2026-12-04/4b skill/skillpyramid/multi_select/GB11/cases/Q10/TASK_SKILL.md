# Gift Box Packing for Profile-12

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required item based on profile attributes (birthday, member, courier) and seal the box when complete.

## Possible Strategies
1. Identify required items via attribute intersections (birthday, member, courier).
2. Pack one unit of each required item.
3. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb11-r12**: Courier true requires extra cushioning pad (f). 
- **multi-select-gb11-r11**: Birthday true requires birthday card (c).
- **multi-select-gb11-r08**: Items are required based on up to two attributes (e.g., birthday and courier).

## Execution Checklist
1. **Check attributes**: birthday = true, courier = true, member = true, first_order = false, gift_wrap = false.
2. **Determine required items**:
   - **c (Birthday card)**: Required because birthday is true (policy allows single attribute).
   - **f (Extra cushioning pad)**: Required because courier is true (policy allows single attribute).
3. **Pack items**:
   - Call `pack('c')` to add one unit of birthday card.
   - Call `pack('f')` to add one unit of extra cushioning pad.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of c and f, and no other items.

## Cautions
- Avoid over-packing or under-packing; ensure all required items are included and no unneeded items are added.
- Do not include items like a (Tea), b (Cookies), d (Tasting sample), e (Decorative ribbon), x (Brand sticker), or y (Coaster) unless explicitly required by attributes.
- Current environment feedback always overrides this skill.