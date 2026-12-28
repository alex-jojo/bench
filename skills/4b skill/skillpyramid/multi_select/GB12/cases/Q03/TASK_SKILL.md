# Attribute-Based Item Selection and Sealing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines required items based on order attributes and seals the box when exactly one unit of each required item is packed.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order) to identify required items.
2. Pack one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **attribute-based-item-selection-and-sealing**: Uses order attributes to determine required items and seals when exactly one unit of each is packed.
- **multi-select-gb12-r17**: Confirms that `c` (Birthday card) is required when `birthday` is true and `e` (Decorative ribbon) is required when `gift_wrap` is true.
- **multi-select-gb12-r11**: Indicates that `x` (Brand sticker) is required when `member` is true.

## Execution Checklist
1. **Check order attributes**:
   - `birthday` is true → pack `c` (Birthday card).
   - `first_order` is true → pack `a` (Tea), `b` (Cookies).
   - `member` is true → pack `x` (Brand sticker).
   - `gift_wrap` is false → do not pack `e` (Decorative ribbon).
   - `courier` is false → do not pack `d` (Tasting sample), `f` (Extra cushioning pad), `y` (Coaster).

2. **Pack items**:
   - Call `pack("a")`
   - Call `pack("b")`
   - Call `pack("c")`
   - Call `pack("x")`

3. **Seal the box**:
   - Call `seal()` only after confirming the box contains exactly one unit of each required item (`a`, `b`, `c`, `x`) and no other items.

## Cautions
- Ensure no extra items are added beyond required ones.
- Verify that all required items are packed exactly once.
- Sealing is only allowed when the box meets the exact item count criteria.
- Current observations and environment feedback always override this skill.