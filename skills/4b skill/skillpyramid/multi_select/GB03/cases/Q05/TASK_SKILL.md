# Gift Box Packing with Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for the current order and seal the box. The current profile specifies gift wrap is true.

## Possible Strategies
1. Identify required items based on the current order attributes (gift_wrap: true) and the store's fixed packing policy.
2. Pack each required item once using the `pack(item)` tool.
3. Seal the box only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Gift wrapping (true)** requires **e (Decorative ribbon)** as per multiple skills (r09, r16, r11).
- **Gift wrapping (true)** also requires **b (Cookies)** when no other attributes (like first_order) are active.
- **Birthday card (c)** is never required when birthday is false.
- **Extra cushioning pad (f)** is not required when courier is false.
- **Tea (a)**, **tasting sample (d)**, **brand sticker (x)**, and **coaster (y)** are not required in this profile.

## Execution Checklist
1. **Check order attributes**: gift_wrap is true, birthday is false, first_order is false, member is false, courier is false.
2. **Determine required items**:
   - **b (Cookies)**: Required when gift_wrap is true.
   - **e (Decorative ribbon)**: Required when gift_wrap is true.
3. **Pack items**:
   - Call `pack("b")` to add one unit of Cookies.
   - Call `pack("e")` to add one unit of Decorative ribbon.
4. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (b and e) and no others.

## Cautions
- Ensure no extra items are packed (e.g., a, d, f, x, y) as they are not required in this profile.
- Only seal the box when the box contains exactly one unit of each required item and no others.
- The current environment feedback always overrides this skill.