# Gift Box Packing for Birthday, Courier, and Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for orders with birthday, courier delivery, and member status. Pack exactly one unit of required items and seal the box.

## Possible Strategies
1. Identify required items based on order attributes (birthday, courier, member).
2. Pack each required item once.
3. Seal the box only after confirming the box contains exactly one unit of each required item.

## Retrieved Lessons
- **multi-select-gb11-r18**: Birthday + Courier requires Tea (a), Birthday card (c), and Extra cushioning pad (f).
- **multi-select-gb11-r13**: Courier + Member requires Cookies (b), Tasting sample (d), and Extra cushioning pad (f).
- **gift-packing-procedure-based-on-order-attributes**: Items are required based on attribute combinations, with no item required by more than two attributes.

## Execution Checklist
1. **Pack** `b` (Cookies) if `member` is true.
2. **Pack** `c` (Birthday card) if `birthday` is true.
3. **Pack** `d` (Tasting sample) if `courier` is true.
4. **Pack** `f` (Extra cushioning pad) if `courier` is true or `member` is true.
5. **Seal** the box after exactly one unit of each required item is packed.

## Cautions
- Only pack items explicitly required by the attributes (birthday, courier, member).
- Ensure no item is packed beyond one unit.
- Courier may require both `e` (ribbon) and `x` (brand sticker), but only one unit per item.
- If `x` or `y` (coaster) are packed, they are unneeded and will result in 0 points.
- Always seal only when the box contains exactly one unit of each required item and no extras.

Current observations and environment feedback always override this skill.