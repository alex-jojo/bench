# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes (birthday, member, courier) and seal the box.

## Possible Strategies
1. Identify required items based on the current order attributes:
   - Birthday: Include "Birthday card" (c)
   - Member: Include "Brand sticker" (x)
   - Courier: Include "Decorative ribbon" (e) and "Extra cushioning pad" (f)
2. Pack one unit of each required item.
3. Seal the box after confirming it contains exactly one unit of each required item.

## Retrieved Lessons
- Use order attributes to determine item inclusion (gift-packing-based-on-order-attributes).
- Include items relevant to courier delivery (multi-select-gb02-r17).
- Ensure exactly one unit per required item (multi-select-gb02-r12).

## Execution Checklist
1. Check if "Birthday card" (c) is required due to birthday being true.
2. Check if "Brand sticker" (x) is required due to member being true.
3. Check if "Decorative ribbon" (e) and "Extra cushioning pad" (f) are required due to courier being true.
4. Call `pack("c")`, `pack("x")`, `pack("e")`, and `pack("f")`.
5. Confirm the box contains exactly one unit of each required item.
6. Call `seal()`.

## Cautions
- Do not pack items not required by any attribute.
- Ensure no extra copies of required items are added.
- Only call `seal()` when the box contains exactly one unit of each required item.
- Adjust strategies if the environment feedback indicates different requirements.