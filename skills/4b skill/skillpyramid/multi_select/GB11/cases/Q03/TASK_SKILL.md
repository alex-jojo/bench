# Gift Box Packing for Birthday, First Order, and Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attribute-driven gift packing for orders with birthday: true, first_order: true, and member: true. Pack exactly one unit of each required item and seal the box.

## Possible Strategies
1. Identify required items based on order attributes (birthday, first_order, member).
2. Pack one unit of each required item.
3. Seal the box after all required items are packed.

## Retrieved Lessons
- **multi-select-gb11-r02**: First_order and member status require cookies (b).
- **multi-select-gb11-r08**: Birthday: true requires birthday card (c).
- **gift-packing-procedure-based-on-order-attributes**: Fixed packing rules based on attribute combinations.

## Execution Checklist
- **Pack** `b` (Cookies) because `first_order` is true and `member` is true.
- **Pack** `c` (Birthday card) because `birthday` is true.
- **Seal** the box after exactly one unit of each required item is packed.

## Cautions
- Ensure no extra items are packed. Verify that each item is required by at most two attributes.
- Current observations and environment feedback always override this skill.