# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level skill that orchestrates gift packing by evaluating boolean order attributes (gift_wrap, courier) to determine required items and ensure proper sealing.

## Possible Strategies
1. Identify required items based on order attributes (gift_wrap, courier).
2. Pack exactly one unit of each required item.
3. Seal the box only when it contains exactly one unit of every required item and no others.

## Retrieved Lessons
- **gift-packing-based-on-order-attributes**: Use attributes to determine required items.
- **multi-select-gb02-r02**: e (decorative ribbon) is required if gift_wrap is true.
- **multi-select-gb02-r17**: f (extra cushioning pad) is required if courier and gift_wrap are both true.

## Execution Checklist
1. **Check attributes**: 
   - If `gift_wrap` is true → pack `e`.
   - If `courier` is true → pack `f`.
   - If both `courier` and `gift_wrap` are true → pack `f`.
2. **Pack items**:
   - Call `pack("e")` if `gift_wrap` is true.
   - Call `pack("f")` if `courier` is true and `gift_wrap` is true.
3. **Seal the box**:
   - Call `seal()` only after the box contains exactly one unit of each required item and no others.

## Cautions
- Ensure no extra items are packed unless confirmed by attributes.
- Verify that all required items are included once before sealing.
- Current environment feedback always overrides this skill.