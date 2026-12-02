# Gift Packing Based on Attribute Combinations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for courier delivery with birthday and gift wrap attributes.

## Possible Strategies
1. Identify required items via attribute combinations (birthday, courier, gift_wrap).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **gift-packing-attribute-combinations**: Use attribute combinations to determine item inclusion.
- **multi-select-gb07-r06**: For birthday: true, gift_wrap: true, courier: true, required items include c (Birthday card), e (Decorative ribbon), d (Tasting sample), f (Extra cushioning pad).
- **multi-select-gb07-r16**: For birthday: true and courier: true, required items include c (Birthday card) and f (Extra cushioning pad).

## Execution Checklist
1. **Check order attributes**: birthday: true, courier: true, gift_wrap: true.
2. **Pack required items**:
   - **c (Birthday card)**: Required for birthday.
   - **e (Decorative ribbon)**: Required for gift_wrap.
   - **d (Tasting sample)**: Required for courier and gift_wrap combination.
   - **f (Extra cushioning pad)**: Required for courier.
3. **Seal** the box only after confirming the box contains exactly one unit of each required item (c, e, d, f) and no others.

## Cautions
- Avoid packing unneeded items (e.g., a, b, x, y).
- Confirm exactly one unit per required item.
- Check attribute combinations against policy (up to two attributes per item).
- Current observations and environment feedback always override this skill.