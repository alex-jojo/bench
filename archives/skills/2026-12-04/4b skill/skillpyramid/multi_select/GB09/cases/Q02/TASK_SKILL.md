# Gift Packing for Birthday and First Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required shelf items for a birthday and first-order purchase, then seal the box.

## Possible Strategies
1. Identify required items based on order attributes: birthday (true) and first_order (true).
2. Pack items required by the policy: a (Tea), b (Cookies), c (Birthday card), and d (Tasting sample).
3. Seal the box after confirming exactly one unit of each required item is present.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: First_order requires a, b, d; birthday requires c.
- **multi-select-gb09-r16**: First_order requires a and b, but d is not required in this profile (birthday is true, so d is included per policy).

## Execution Checklist
1. **Pack a (Tea)**: Required by first_order.
2. **Pack b (Cookies)**: Required by first_order.
3. **Pack c (Birthday card)**: Required by birthday.
4. **Pack d (Tasting sample)**: Required by first_order.
5. **Seal** the box after confirming exactly one unit of each required item (a, b, c, d) is present.

## Cautions
- Ensure no extra items are packed (e, f, x, y are not required in this profile).
- Policy depends on fixed rules; verify that all required items are packed and no others are included.
- If the box contains extra items or missing required items, sealing will fail.