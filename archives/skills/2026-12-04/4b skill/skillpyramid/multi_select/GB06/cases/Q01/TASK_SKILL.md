# Attribute-Based Gift Packing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item based on order attributes and seal the box when complete. No items are required when all attributes are false.

## Possible Strategies
1. Evaluate order attributes (birthday, member, first_order, gift_wrap, courier).
2. Identify required items based on attribute conditions:
   - Always required: None (all attributes are false).
   - Never required: All items (no attributes trigger inclusion).
   - Required by attributes: None (no attributes are true).
3. Pack no items if no attributes are true.
4. Seal the box when it contains exactly one unit of each required item (none in this case).

## Retrieved Lessons
- **attribute-driven-gift-packing**: Items are required only if their attributes are true. With all attributes false, no items are required.
- **gift-packing-attribute-mapping**: No attribute combinations trigger item inclusion when all attributes are false.
- **multi-select-gb06-r16**: In profiles with no true attributes, no items are required (e.g., `c` is only required if `birthday` is true, which it is not).

## Execution Checklist
1. Check order attributes: `birthday`, `member`, `first_order`, `gift_wrap`, `courier` are all false.
2. Confirm no items are required (no attributes are true).
3. Pack no items (box remains empty).
4. Seal the box when it contains exactly one unit of each required item (none) and no others.

## Cautions
- If any item is packed mistakenly, it is unneeded and penalized.
- Sealing must occur only when the box meets the criteria (empty in this case).
- No items should be added beyond the required ones (none in this profile).
- The policy ensures items are never removed once packed, so the box must be sealed immediately after packing.