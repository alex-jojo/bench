# Gift Packing for First Order with Courier Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a first-order courier delivery, ensuring the box contains only the necessary items and is sealed correctly.

## Possible Strategies
1. Identify required items based on `first_order` and `courier` attributes.
2. Use fixed packing policy rules and retrieved skill patterns to determine which items are required.
3. Ensure exactly one unit of each required item is packed and no extras.

## Retrieved Lessons
- Lessons from multi-select-gb03-r11 (first_order/true, courier/true): Pack items `a`, `b`, `d`, `f`.
- Lessons from multi-select-gb03-r18 (first_order/true, courier/true): Pack items `a`, `b`, `d`, `f`.
- Lessons from multi-select-gb03-r02 (courier/true, first_order/false): Pack items `a`, `b`, `e`, `f`, `x`, but this profile has `first_order/true`, so `e` and `x` are not required.

## Execution Checklist
1. **Pack `a` (Tea)**: Required when `courier` is true.
2. **Pack `b` (Cookies)**: Required when `first_order` is true and `courier` is true.
3. **Pack `d` (Tasting sample)**: Required when `courier` is true.
4. **Pack `f` (Extra cushioning pad)**: Required when `courier` is true.
5. **Do not pack `c` (Birthday card)**: `birthday` is false.
6. **Do not pack `e` (Decorative ribbon)**: Not required in this profile.
7. **Do not pack `x` (Brand sticker)**: Not required in this profile.
8. **Do not pack `y` (Coaster)**: Not required in this profile.
9. **Seal** the box only when it contains exactly one unit of each required item (`a`, `b`, `d`, `f`) and no others.

## Cautions
- Do not assume items are required based on attribute names; verify against fixed policy rules and retrieved skill logic.
- Ensure no extra items are included beyond the required ones.
- The box must contain exactly one unit of each required item and no others to qualify for a successful seal.