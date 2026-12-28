# Gift Box Packing for First Order with Courier and Gift Wrap

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for a first-order with courier delivery and gift wrap. Pack exactly one unit of each required item and seal the box.

## Possible Strategies
1. Identify required items based on order attributes: `first_order` (true), `courier` (true), `gift_wrap` (true).
2. Pack items a (Tea), b (Cookies), d (Tasting sample), f (Extra cushioning pad), and e (Decorative ribbon) as they align with the required attributes.
3. Seal the box after confirming exactly one unit of each required item is packed.

## Retrieved Lessons
- **multi-select-gb11-r13**: First_order and courier require d (Tasting sample) and f (Extra cushioning pad). Gift_wrap requires e (Decorative ribbon).
- **multi-select-gb11-r08**: Gift_wrap (true) requires e (Decorative ribbon). First_order (true) requires a (Tea) and b (Cookies).
- **gift-packing-procedure-based-on-order-attributes**: Pack items based on attributes and seal only when exact item counts are met.

## Execution Checklist
1. **Check attributes**: Confirm `first_order` (true), `courier` (true), `gift_wrap` (true).
2. **Pack required items**:
   - `a` (Tea) – required for `first_order`.
   - `b` (Cookies) – required for `first_order`.
   - `d` (Tasting sample) – required for `courier`.
   - `f` (Extra cushioning pad) – required for `courier`.
   - `e` (Decorative ribbon) – required for `gift_wrap`.
3. **Seal the box** after exactly one unit of each required item is packed.

## Cautions
- Do not assume items are required unless explicitly determined by order attributes.
- Verify shelf inventory availability before packing.
- Only seal when the box contains exactly one unit of each required item and no extras.
- Unneeded items in failed attempts do not count as successful.