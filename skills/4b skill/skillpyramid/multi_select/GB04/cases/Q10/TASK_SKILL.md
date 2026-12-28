# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that abstracts the common logic of determining which items to pack based on order attributes, ensuring the box contains exactly the required items for the given order profile.

## Possible Strategies
Evaluate each shelf item against order attributes to determine required items. Birthday, member, and courier status influence which items are included.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Abstract skill that determines gift packing requirements based on order attributes.
- **multi-select-gb04-r01**: Birthday card and courier-related items are always required if their attributes are true.
- **multi-select-gb04-r11**: Member status influences packing of brand stickers, but only in specific profiles.

## Execution Checklist
1. **Check order attributes**: birthday is true, courier is true, member is true.
2. **Pack required items**:
   - If `birthday` is true, pack `c` (Birthday card).
   - If `courier` is true, pack `f` (Extra cushioning pad).
   - If `member` is true, pack `x` (Brand sticker).
3. **Ensure exactly one unit of each required item**.
4. **Seal the box** only when it contains exactly one unit of each required item and no others.

## Cautions
- Do not assume items are required based on attribute names alone. Verify against fixed packing policy and order specifics.
- The policy is fixed and does not change based on external factors.
- Items are only packed if explicitly required by the attributes.
- The sealed box must contain exactly the required items, no more, no less.
- The order attributes are the sole determinants of packing requirements.

Current observations and environment feedback always override this skill.