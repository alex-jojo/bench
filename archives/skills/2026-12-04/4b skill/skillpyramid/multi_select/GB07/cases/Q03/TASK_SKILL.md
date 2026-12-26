# Gift Box Packing for Member with Birthday, First Order, and No Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a member with a birthday, first order, and no gift wrapping. The box must contain exactly one unit of each required item and no other items before sealing.

## Possible Strategies
1. **Check Attributes**: Evaluate each shelf item against the profile attributes (birthday, member, first_order, gift_wrap).
2. **Apply Policy**: Use the fixed packing policy to select items required by up to two attributes.
3. **Confirm Requirements**: Ensure exactly one unit of each required item is packed and no extras.

## Retrieved Lessons
- **multi-select-gb07-r19**: Member and first_order require tea (a), cookies (b), tasting sample (d), ribbon (e), cushioning pad (f), and coaster (y).
- **multi-select-gb07-r15**: Birthday requires birthday card (c) when true.
- **multi-select-gb07-r14**: Member requires brand sticker (x) when true.

## Execution Checklist
1. **Pack tea (a)**: Required by member (true).
2. **Pack cookies (b)**: Required by member (true).
3. **Pack birthday card (c)**: Required by birthday (true).
4. **Pack tasting sample (d)**: Required by first_order (true).
5. **Pack ribbon (e)**: Required by member (true).
6. **Pack cushioning pad (f)**: Required by first_order (true).
7. **Pack brand sticker (x)**: Required by member (true).
8. **Pack coaster (y)**: Required by first_order (true).
9. **Seal the box**: Only after confirming exactly one unit of each required item is present.

## Cautions
- Avoid adding items not required by attributes (e.g., decorative ribbon if gift_wrap is false).
- Ensure no extra copies of required items.
- Confirm sealing occurs only when all required items are present.
- Current observations and environment feedback always override this skill.