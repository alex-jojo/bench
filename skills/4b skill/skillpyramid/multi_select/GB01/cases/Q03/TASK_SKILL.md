# Gift Box Packing for Birthday, First Order, and Member

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Pack exactly one unit of each required shelf item for an order with birthday: true, first_order: true, and member: true. Seal the box after confirming the correct items are packed.

## Possible Strategies
1. Identify required items based on the order attributes: birthday, first_order, and member.
2. Pack exactly one unit of each required item.
3. Seal the box only after confirming the box contains exactly one unit of each required item and no others.

## Retrieved Lessons
- **Birthday (true):** Include the birthday card (c).
- **First Order (true) + Member (true):** Include tea (a), cookies (b), and extra cushioning pad (f).
- **Member (true):** Brand sticker (x) is not required in this profile based on evidence.
- **Courier (false):** Tasting sample (d), decorative ribbon (e), and coaster (y) are not required.

## Execution Checklist
1. **Pack** `a` (Tea) - Required for first_order and member.
2. **Pack** `b` (Cookies) - Required for first_order.
3. **Pack** `c` (Birthday card) - Required for birthday.
4. **Pack** `f` (Extra cushioning pad) - Required for first_order.
5. **Seal** the box after confirming exactly one unit of each required item is present.

## Cautions
- Ensure no extra items are packed (e.g., x, d, e, y are not required here).
- Follow the fixed packing policy strictly.
- Current observations and environment feedback always override this skill.