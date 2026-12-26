# Gift Packing Based on Order Attributes

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing based on customer order attributes (birthday, member, courier) to pack exactly one unit of each required shelf item and seal the box.

## Possible Strategies
1. Evaluate order attributes: birthday (true), member (true), courier (true).
2. Apply item-specific rules:
   - Birthday card (c) is required when birthday is true.
   - Decorative ribbon (e) is required when courier is true.
   - Extra cushioning pad (f) is required when courier is true.
3. Pack exactly one unit of each required item and seal the box.

## Retrieved Lessons
- **multi-select-gb06-r16**: Requires birthday card (c), decorative ribbon (e), and extra cushioning pad (f) when birthday and courier are true.
- **attribute-driven-gift-packing**: Maps courier (true) to require e and f, and birthday (true) to require c.
- **gift-packing-attribute-mapping**: Confirms courier and birthday attributes directly link to required items.

## Execution Checklist
1. Pack `c` (Birthday card) because `birthday` is true.
2. Pack `e` (Decorative ribbon) because `courier` is true.
3. Pack `f` (Extra cushioning pad) because `courier` is true.
4. Seal the box only when it contains exactly one unit of `c`, `e`, and `f` with no other items.

## Cautions
- Do not pack items not explicitly required by the attributes (e.g., `a`, `b`, `d`, `x`, `y`).
- Ensure the box contains exactly one unit of each required item and no extras.
- Avoid over-packing based on unconfirmed attributes (e.g., `member` does not require `x` in this profile).
- Current observations and environment feedback always override this skill.