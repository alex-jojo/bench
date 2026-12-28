# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required items based on order attributes (birthday, courier, first_order, gift_wrap) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Identify required items using the order attributes.
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Maps attributes to items (birthday → c, courier → f, gift_wrap → d, first_order → a/b).
- **multi-select-gb12-r15**: Confirms c (birthday), f (courier), d (gift_wrap) as required.
- **multi-select-gb12-r17**: Confirms a (birthday + gift_wrap), e (gift_wrap) as required.
- **multi-select-gb12-r02**: Confirms a/b (first_order) as required.

## Execution Checklist
1. **Check order attributes**: birthday=true, courier=true, first_order=true, gift_wrap=true.
2. **Pack required items**:
   - **a (Tea)**: Required by birthday and gift_wrap (two attributes).
   - **b (Cookies)**: Required by first_order (one attribute).
   - **c (Birthday card)**: Required by birthday (one attribute).
   - **d (Tasting sample)**: Required by gift_wrap (one attribute).
   - **e (Decorative ribbon)**: Required by gift_wrap (one attribute).
   - **f (Extra cushioning pad)**: Required by courier (one attribute).
3. **Seal the box** only after all required items are packed once.

## Cautions
- Ensure items are required by at most two attributes.
- Avoid adding unneeded items (e.g., x, y, e in some profiles).
- Verify the box contains exactly one unit of each required item before sealing.
- Current environment feedback always overrides this skill.