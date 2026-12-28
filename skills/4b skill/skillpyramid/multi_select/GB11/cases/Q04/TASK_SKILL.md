# Gift Box Packing for Birthday and Member Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for orders with `birthday: true` and `member: true`. Ensure exactly one unit of each required item is packed and sealed.

## Possible Strategies
1. **Identify required items** based on `birthday` and `member` attributes.
2. **Pack one unit** of each required item.
3. **Seal** the box only when it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **`gift-packing-procedure-based-on-order-attributes`**: Required items are determined by attribute combinations (e.g., `member` true → cookies, `birthday` true → birthday card).
- **`multi-select-gb11-r08`**: Birthday card is required when `birthday` is true, and cookies are required when `member` is true.

## Execution Checklist
1. **Check attributes**: Confirm `birthday: true` and `member: true`.
2. **Pack cookies (b)**: Required when `member` is true.
3. **Pack birthday card (c)**: Required when `birthday` is true.
4. **Seal the box**: Only after exactly one unit of each required item is packed (no extras).

## Cautions
- **Unresolved uncertainty**: Items like `x (Brand sticker)` or `y (Coaster)` may be required in other scenarios but are not confirmed here.
- **Fixed policy**: Items are required based on attribute combinations, not item names.
- **Sealing rules**: Seal only when the box contains exactly one unit of each required item and no others.

Current observations and environment feedback always override this skill.