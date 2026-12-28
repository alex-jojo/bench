# Gift Box Packing for Birthday, Courier, and Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box with exactly one unit of each required item based on the order's birthday, courier, and member attributes, then seal the box.

## Possible Strategies
1. Confirm the order attributes: birthday is true, courier is true, and member is true.
2. Pack items required by the fixed policy based on these attributes.
3. Seal the box only after all required items are packed without extras.

## Retrieved Lessons
- **pack-birthday-card-on-birthday**: Pack the birthday card (c) when the birthday attribute is true.
- **multi-select-gb03-r18**: Pack items based on courier and member attributes, including birthday card when applicable.
- **multi-select-gb03-r17**: Pack items like cushioning pad (f) and tasting sample (d) when courier is true.

## Execution Checklist
1. **Pack** item `b` (Cookies) if `member` is true.
2. **Pack** item `c` (Birthday card) if `birthday` is true.
3. **Pack** item `d` (Tasting sample) if `courier` is true.
4. **Pack** item `e` (Decorative ribbon) if `birthday` is true.
5. **Pack** item `f` (Extra cushioning pad) if `courier` is true.
6. **Pack** item `x` (Brand sticker) if `member` is true.
7. **Seal** the box only when it contains exactly one unit of each required item (b, c, d, e, f, x) and no others.

## Cautions
- Ensure no extra items are packed (e.g., `a` (Tea) or `y` (Coaster) are not required here).
- Verify courier and member attributes before packing.
- Only pack items explicitly required by the fixed policy. Do not assume additional items are needed.
- If the box contains unexpected items, seal only after confirming all items are required.