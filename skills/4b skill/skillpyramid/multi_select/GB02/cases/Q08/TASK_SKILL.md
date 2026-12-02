# Gift Packing Based on Birthday Attribute

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for a birthday-themed order, ensuring the box contains only the necessary items and is sealed correctly.

## Possible Strategies
1. Identify required items based on the `birthday` attribute being true.
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **`gift-packing-based-on-order-attributes`**: Items are required based on up to two attributes. The `birthday` attribute directly triggers the inclusion of the "Birthday card" (item `c`).
- **`multi-select-gb02-r04`**: In Profile-14, the "Birthday card" (item `c`) is required when `birthday` is true, regardless of other attributes.
- **`multi-select-gb02-r17`**: The "Birthday card" (item `c`) is required when `birthday` is true, even if other attributes (like `first_order` or `gift_wrap`) are false.

## Execution Checklist
1. **Check the `birthday` attribute**: Confirm it is true (as per the current order).
2. **Pack the "Birthday card" (item `c`)**: Add one unit of item `c` to the box.
3. **Seal the box**: Call `seal()` only after the box contains exactly one unit of item `c` and no other items.

## Cautions
- Only include items explicitly required by the `birthday` attribute. Do not add extra items like `a` (Tea) or `d` (Tasting sample) unless other attributes (e.g., `gift_wrap`) are true.
- Ensure the box contains exactly one unit of each required item and no duplicates or extras.
- The sealing step must occur only after all required items are confirmed to be present once.

Current observations and environment feedback always override this skill.