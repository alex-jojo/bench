# Gift Box Packing for Courier Delivery with Member and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a courier delivery order with a store member and gift wrapping, then seal the box.

## Possible Strategies
1. Identify required items based on order attributes: courier (true), member (true), gift_wrap (true), and birthday (false).
2. Use the "gift-packing-by-attributes" policy to determine which items are required by the attributes.
3. Pack exactly one unit of each required item and seal the box only when all required items are present.

## Retrieved Lessons
- **Member (true)**: Requires "Brand sticker" (x).
- **Courier (true)**: Requires "Coaster" (y).
- **Gift wrap (true)**: Requires "Decorative ribbon" (e) and "Extra cushioning pad" (f).
- **Birthday (false)**: Excludes "Birthday card" (c).
- **First_order (false)**: Excludes "Cookies" (b) and "Tasting sample" (d).

## Execution Checklist
1. **Pack** "e" (Decorative ribbon) if gift_wrap is true.
2. **Pack** "f" (Extra cushioning pad) if gift_wrap is true.
3. **Pack** "x" (Brand sticker) if member is true.
4. **Pack** "y" (Coaster) if courier is true.
5. **Seal** the box only after confirming it contains exactly one unit of each required item (e, f, x, y) and no other items.

## Cautions
- Ensure no items are added beyond those required by the policy.
- Verify that all required items are included before sealing.
- If any required item is missing, the sealed box will fail the task_success check.
- The policy states that items are required based on at most two attributes, so cross-attribute dependencies must be carefully checked.