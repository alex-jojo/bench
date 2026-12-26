# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing based on customer order attributes (first_order, birthday, courier, gift_wrap, member).

## Possible Strategies
1. Evaluate order attributes to determine required items.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Guides attribute-to-item mapping.
- **multi-select-gb06-r05**: First order logic with member status.
- **attribute-driven-gift-packing**: Framework for dynamic packing decisions.

## Execution Checklist
1. **Check order attributes**: 
   - `first_order` is true, `birthday` is false, `member` is false, `gift_wrap` is false, `courier` is false.
2. **Determine required items**:
   - `a` (Tea): Required by `first_order` (true).
   - `b` (Cookies): Required by `first_order` (true).
   - `c` (Birthday card): Not required (birthday is false).
   - `d` (Tasting sample): Not required (courier is false).
   - `e` (Decorative ribbon): Not required (gift_wrap is false).
   - `f` (Extra cushioning pad): Not required (courier is false).
   - `x` (Brand sticker): Not required (member is false).
   - `y` (Coaster): Not required (gift_wrap is false).
3. **Pack items**:
   - Call `pack("a")` to add Tea.
   - Call `pack("b")` to add Cookies.
4. **Seal the box**:
   - Call `seal()` when the box contains exactly one unit of `a` and `b`.

## Cautions
- Ensure no extra items are packed.
- Verify that all required items are included.
- Only seal when the box contains exactly one unit of each required item.
- Current environment feedback always overrides this skill.