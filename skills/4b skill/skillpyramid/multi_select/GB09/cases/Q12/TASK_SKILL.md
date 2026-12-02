# Gift Box Packing for First Order (Courier Delivery)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack a gift box for a first-order courier delivery by applying order attributes (first_order, courier) to determine required items and seal the box.

## Possible Strategies
1. Evaluate order attributes to determine required items.
2. Pack one unit of each required item.
3. Seal the box only after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Use order attributes to determine required items. First_order requires a (Tea), b (Cookies), and d (Tasting sample). Courier requires f (Extra cushioning pad).
- **multi-select-gb09-r16**: First_order requires a and b, but d and f are not required in this profile. However, courier requires f, so it is included.

## Execution Checklist
1. Check order attributes: first_order is true, courier is true.
2. Pack a (Tea) if first_order is true.
3. Pack b (Cookies) if first_order is true.
4. Pack d (Tasting sample) if first_order is true and courier is true.
5. Pack f (Extra cushioning pad) if courier is true.
6. Confirm the box contains exactly one unit of each required item (a, b, d, f).
7. Seal the box when the above condition is met.

## Cautions
- Assumes attributes map to required items as defined by the store's fixed policy.
- Verify item presence on shelf before packing.
- Do not include extra items; only pack required items based on attributes.
- If courier is true, ensure f is included.
- If first_order is true, ensure a and b are included.
- If first_order and courier are both true, ensure d is included.