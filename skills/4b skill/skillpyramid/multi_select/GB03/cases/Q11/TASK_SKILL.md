# Gift Box Packing for Member, Gift Wrap, and Courier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of required items for an order with member status, gift wrap, and courier delivery. The box must contain only required items and no extras.

## Possible Strategies
1. **Identify required items** based on the order attributes: member (true), gift_wrap (true), courier (true), and first_order (false), birthday (false).
2. **Pack one unit** of each required item using the `pack(item)` command.
3. **Seal the box** only after confirming it contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **multi-select-gb03-r10**: Requires `b (Cookies)`, `e (Decorative ribbon)`, `f (Extra cushioning pad)`, and `d (Tasting sample)` when `gift_wrap` and `courier` are true.
- **multi-select-gb03-r09**: Requires `b (Cookies)` if `gift_wrap` is true and `f (Extra cushioning pad)` if `courier` is true.
- **multi-select-gb03-r16**: Requires `d (Tasting sample)` if `courier` is true and `e (Decorative ribbon)` if `gift_wrap` is true.

## Execution Checklist
- **Pack** `b` (Cookies) if `gift_wrap` is true.
- **Pack** `e` (Decorative ribbon) if `gift_wrap` is true.
- **Pack** `f` (Extra cushioning pad) if `courier` is true.
- **Pack** `d` (Tasting sample) if `courier` is true.
- **Seal** the box only after confirming the box contains exactly one unit of each required item and no others.

## Cautions
- **Avoid packing extra items** (e.g., `a`, `c`, `x`, `y`) unless explicitly required by the policy.
- **Verify** that all required items are included and no extras are present before sealing.
- **Do not seal** the box until the box contains exactly one unit of each required item.