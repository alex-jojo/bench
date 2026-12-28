# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine required shelf items based on order attributes (birthday, member, first_order, gift_wrap, courier) and seal the box when exactly one unit of each required item is packed.

## Possible Strategies
1. **Identify required items** based on order attributes:
   - **gift_wrap** is true → require **d (Tasting sample)** and **e (Decorative ribbon)**.
   - **birthday** is false → **c (Birthday card)** is not required.
   - **courier** is false → **f (Extra cushioning pad)** is not required.
   - **member** and **first_order** are false → **a (Tea)**, **b (Cookies)**, **x (Brand sticker)**, **y (Coaster)** are not required.
2. **Pack one unit** of each required item.
3. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Uses order attributes to determine required items and seals the box when exactly one unit of each is packed.
- **multi-select-gb12-r15**: Identifies gift wrapping requirements (d and e when gift_wrap is true).
- **multi-select-gb12-r17**: Determines item inclusion based on attributes (e required for gift_wrap, d included but not tied to attributes).

## Execution Checklist
1. **Check order attributes**:
   - gift_wrap is true → pack d and e.
   - birthday is false → do not pack c.
   - courier is false → do not pack f.
   - member and first_order are false → do not pack a, b, x, y.
2. **Pack items**:
   - Call `pack('d')` and `pack('e')`.
3. **Seal the box**:
   - Call `seal()` only when the box contains exactly one unit of d and e.

## Cautions
- Assumes fixed packing policy; may not account for environmental variations or unexpected item requirements.
- Ensure no extra items are packed beyond required ones.
- Sealing is only allowed when the box meets the exact item count criteria.